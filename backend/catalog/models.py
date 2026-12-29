from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver

from common.models import SoftDeleteModel

U = settings.AUTH_USER_MODEL


class Category(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Product(SoftDeleteModel):
    seller = models.ForeignKey(U, models.CASCADE, related_name="products")
    category = models.ForeignKey(Category, models.PROTECT)
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.PositiveIntegerField(validators=[MinValueValidator(100)])
    stock = models.PositiveIntegerField(null=True, blank=True)
    thumbnail = models.FileField(upload_to="public/")
    file = models.FileField(upload_to="protected/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


@receiver(post_delete, sender=Product)
def delete_product_files(sender, instance, **kwargs):
    instance.thumbnail.delete(save=False)
    instance.file.delete(save=False)
