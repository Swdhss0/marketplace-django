from django.conf import settings
from stripe import StripeClient


def client():
    return StripeClient(settings.STRIPE_SECRET_KEY)
