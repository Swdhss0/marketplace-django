from django.conf import settings
from django.db import models

U = settings.AUTH_USER_MODEL


class Follow(models.Model):
    follower = models.ForeignKey(U, models.CASCADE, related_name="following")
    seller = models.ForeignKey(U, models.CASCADE, related_name="followers")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["follower", "seller"], name="unique_follow")]
