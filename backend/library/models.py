from django.conf import settings
from django.db import models

U = settings.AUTH_USER_MODEL


class MyList(models.Model):
    user = models.ForeignKey(U, models.CASCADE)
    name = models.CharField(max_length=50)


class MyListItem(models.Model):
    mylist = models.ForeignKey(MyList, models.CASCADE, related_name="items")
    product = models.ForeignKey("catalog.Product", models.CASCADE)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["mylist", "product"], name="unique_mylist_item")]
