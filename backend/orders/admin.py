from django.contrib import admin

from common.admin import ReadOnlyAdmin

from .models import CartItem, Order, OrderItem

admin.site.register(CartItem)
admin.site.register([Order, OrderItem], ReadOnlyAdmin)
