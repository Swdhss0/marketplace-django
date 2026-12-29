from django.conf import settings
from django.db.models import Sum
from rest_framework.exceptions import ValidationError

from .models import Payout, SellerAccount, Transfer
from .stripe_client import client


def get_or_create_seller(user):
    seller = SellerAccount.objects.filter(user=user).first()
    if seller:
        return seller
    account = client().v2.core.accounts.create(
        {
            "contact_email": user.email,
            "display_name": user.display_name,
            "identity": {"country": "jp"},
            "dashboard": "express",
            "defaults": {"responsibilities": {"fees_collector": "application", "losses_collector": "application"}},
            "configuration": {"recipient": {"capabilities": {"stripe_balance": {"stripe_transfers": {"requested": True}}}}},
        },
        {"idempotency_key": f"seller-{user.pk}"},
    )
    return SellerAccount.objects.create(user=user, stripe_account_id=account.id)


# def create_onboarding_url(seller):
#     page = f"{settings.SITE_URL}/seller/onboarding"
#     link = client().v2.core.account_links.create(
#         {
#             "account_onboarding": {
#                 "refresh_url": page,
#                 "return_url": page
#             },
#         }
#     )
#     return link.url

def create_onboarding_url(seller):
    page = f"{settings.SITE_URL}/seller/onboarding"
    link = client().v2.core.account_links.create(
        {
            "account": seller.stripe_account_id,
            "use_case": {
                "type": "account_onboarding",
                "account_onboarding": {
                    "refresh_url": page,
                    "return_url": page,
                },
            },
        }
    )
    return link.url


def refresh_status(seller):
    account = client().v2.core.accounts.retrieve(seller.stripe_account_id, {"include": ["configuration.recipient"]})
    status = account.configuration.recipient.capabilities.stripe_balance.stripe_transfers.status
    seller.is_ready = status == "active"
    if seller.is_ready:
        set_manual_payouts(seller)
    seller.save(update_fields=["is_ready"])
    return seller


def as_seller(seller):
    return {"stripe_account": seller.stripe_account_id}


def set_manual_payouts(seller):
    client().v1.balance_settings.update({"payments": {"payouts": {"schedule": {"interval": "manual"}}}}, as_seller(seller))


def available_amount(seller):
    balance = client().v1.balance.retrieve(options=as_seller(seller))
    return sum(b.amount for b in balance.available if b.currency == "jpy")


def reflected_amount(seller):
    earned = Transfer.objects.filter(seller=seller, status="sent").aggregate(total=Sum("amount"))["total"] or 0
    paid_out = (
        Payout.objects.filter(seller=seller)
        .exclude(status__in=["failed", "canceled"])
        .aggregate(total=Sum("amount"))["total"]
        or 0
    )
    return earned - paid_out


def create_payout(seller, amount):
    if amount > available_amount(seller):
        raise ValidationError({"amount": ["出金可能額を超えています。"]})
    result = client().v1.payouts.create({"amount": amount, "currency": "jpy"}, as_seller(seller))
    return Payout.objects.create(seller=seller, amount=amount, stripe_payout_id=result.id, status=result.status)


def sync_payouts(seller):
    for payout in Payout.objects.filter(seller=seller, status__in=["pending", "in_transit"]):
        payout.status = client().v1.payouts.retrieve(payout.stripe_payout_id, options=as_seller(seller)).status
        payout.save(update_fields=["status"])
