from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

U = settings.AUTH_USER_MODEL


class Review(models.Model):
    user = models.ForeignKey(U, models.CASCADE)
    product = models.ForeignKey("catalog.Product", models.CASCADE, related_name="reviews")
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "product"], name="unique_review")]
