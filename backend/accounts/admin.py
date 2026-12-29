from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils import timezone

from catalog.models import Product

from .models import User


@admin.register(User)
class AccountAdmin(UserAdmin):
    ordering = ["email"]
    list_display = ["email", "display_name", "is_staff", "deleted_at"]
    search_fields = ["email", "display_name"]
    fieldsets = [(None, {"fields": ["email", "password", "display_name", "is_active", "is_staff", "is_superuser"]})]
    add_fieldsets = [(None, {"fields": ["email", "display_name", "password1", "password2"]})]
    actions = ["soft_delete", "restore"]

    @admin.action(description="論理削除")
    def soft_delete(self, request, queryset):
        now = timezone.now()
        Product.objects.filter(seller__in=queryset, deleted_at=None).update(deleted_at=now)
        queryset.update(deleted_at=now, is_active=False)

    @admin.action(description="復元（商品は個別に復元）")
    def restore(self, request, queryset):
        queryset.update(deleted_at=None, is_active=True)
