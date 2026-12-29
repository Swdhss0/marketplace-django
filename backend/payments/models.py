from django.conf import settings
from django.db import models

U = settings.AUTH_USER_MODEL


class SellerAccount(models.Model):
    user = models.OneToOneField(U, models.CASCADE)
    stripe_account_id = models.CharField(max_length=255, unique=True)
    is_ready = models.BooleanField(default=False)


class Transfer(models.Model):
    order_item = models.OneToOneField("orders.OrderItem", models.PROTECT)
    seller = models.ForeignKey(SellerAccount, models.PROTECT)
    amount = models.PositiveIntegerField()
    stripe_transfer_id = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, default="pending")


class Payout(models.Model):
    seller = models.ForeignKey(SellerAccount, models.PROTECT)
    amount = models.PositiveIntegerField()
    stripe_payout_id = models.CharField(max_length=255, unique=True)
    status = models.CharField(max_length=20)


class StripeEvent(models.Model):
    event_id = models.CharField(max_length=255, unique=True)
