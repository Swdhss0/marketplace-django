from datetime import timedelta

from django.conf import settings
from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from rest_framework.exceptions import ValidationError
from stripe import StripeError

from catalog.models import Product
from payments.models import SellerAccount
from payments.stripe_client import client

from .models import CartItem, Order, OrderItem

FEE_PERCENT = 10


def has_purchased(user, product):
    return OrderItem.objects.filter(order__user=user, order__status="paid", product=product).exists()


def is_sold_out(product):
    if product.stock is None:
        return False
    taken = OrderItem.objects.filter(
        Q(order__status="paid") | Q(order__status="pending", order__expires_at__gt=timezone.now()),
        product=product,
    ).count()
    return taken >= product.stock


def create_order(user):
    with transaction.atomic():
        ids = CartItem.objects.filter(user=user).values_list("product_id", flat=True)
        products = list(Product.objects.select_for_update().filter(pk__in=ids).order_by("pk"))
        if not products:
            raise ValidationError({"detail": "カートが空です。"})
        ready = set(SellerAccount.objects.filter(is_ready=True).values_list("user_id", flat=True))
        for p in products:
            if p.deleted_at or p.seller_id not in ready or has_purchased(user, p) or is_sold_out(p):
                raise ValidationError({"detail": f"「{p.title}」は購入できません。"})
        order = Order.objects.create(
            user=user,
            total=sum(p.price for p in products),
            expires_at=timezone.now() + timedelta(minutes=31),
        )
        OrderItem.objects.bulk_create(
            [OrderItem(order=order, product=p, price=p.price, fee=p.price * FEE_PERCENT // 100) for p in products]
        )
    return order


def expire_pending(user):
    for order in Order.objects.filter(user=user, status="pending").exclude(stripe_session_id=""):
        try:
            client().v1.checkout.sessions.expire(order.stripe_session_id)
        except StripeError:
            continue
        Order.objects.filter(pk=order.pk, status="pending").update(status="expired")


def start_checkout(user):
    expire_pending(user)
    order = create_order(user)
    lines = [
        {"quantity": 1, "price_data": {"currency": "jpy", "unit_amount": i.price, "product_data": {"name": i.product.title}}}
        for i in order.items.select_related("product")
    ]
    try:
        session = client().v1.checkout.sessions.create(
            {
                "mode": "payment",
                "allowed_payment_method_types": ["card"],
                "line_items": lines,
                "client_reference_id": str(order.pk),
                "expires_at": int(order.expires_at.timestamp()),
                "payment_intent_data": {"transfer_group": f"order-{order.pk}"},
                "success_url": f"{settings.SITE_URL}/checkout/success?order={order.pk}",
                "cancel_url": f"{settings.SITE_URL}/cart",
            }
        )
    except StripeError:
        order.delete()
        raise
    order.stripe_session_id = session.id
    order.save(update_fields=["stripe_session_id"])
    return session.url
