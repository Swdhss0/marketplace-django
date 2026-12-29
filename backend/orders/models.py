from django.conf import settings
from django.db import models

U = settings.AUTH_USER_MODEL


class CartItem(models.Model):
    user = models.ForeignKey(U, models.CASCADE)
    product = models.ForeignKey("catalog.Product", models.CASCADE)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "product"], name="unique_cart")]


class Order(models.Model):
    user = models.ForeignKey(U, models.PROTECT)
    status = models.CharField(max_length=10, default="pending", choices=[(s, s) for s in ["pending", "paid", "expired"]])
    total = models.PositiveIntegerField()
    stripe_session_id = models.CharField(max_length=255, blank=True)
    expires_at = models.DateTimeField()


class OrderItem(models.Model):
    order = models.ForeignKey(Order, models.CASCADE, related_name="items")
    product = models.ForeignKey("catalog.Product", models.PROTECT)
    price = models.PositiveIntegerField()
    fee = models.PositiveIntegerField()
