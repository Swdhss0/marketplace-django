from pathlib import Path

import stripe
from django.conf import settings
from django.db import transaction
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from orders.models import CartItem, Order

from .models import SellerAccount, StripeEvent, Transfer
from .transfers import send_transfers


def mark_paid(order_id):
    with transaction.atomic():
        order = Order.objects.select_for_update().get(pk=order_id)
        if order.status == "paid":
            return order
        order.status = "paid"
        order.save(update_fields=["status"])
        for item in order.items.select_related("product"):
            seller = SellerAccount.objects.get(user_id=item.product.seller_id)
            Transfer.objects.create(order_item=item, seller=seller, amount=item.price - item.fee)
        CartItem.objects.filter(user=order.user, product__in=order.items.values("product")).delete()
    return order


@csrf_exempt
@require_POST
def stripe_webhook(request):
    try:
        secret = Path(settings.STRIPE_WEBHOOK_SECRET_FILE).read_text().strip()
        event = stripe.Webhook.construct_event(request.body, request.headers.get("Stripe-Signature", ""), secret)
    except (OSError, ValueError, stripe.SignatureVerificationError):
        return HttpResponse(status=400)

    session = event.data.object
    if event.type == "checkout.session.completed" and session.payment_status == "paid":
        order = mark_paid(int(session.client_reference_id))
        send_transfers(order, session.payment_intent)
    elif event.type == "checkout.session.expired":
        Order.objects.filter(pk=session.client_reference_id, status="pending").update(status="expired")

    StripeEvent.objects.get_or_create(event_id=event.id)
    return HttpResponse(status=200)
