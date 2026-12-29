from django.contrib import admin
from django.utils.html import format_html

from .models import Category, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["title", "seller", "price", "stock", "deleted_at", "download"]
    search_fields = ["title"]
    actions = ["soft_delete", "restore"]

    @admin.display(description="ファイル")
    def download(self, product):
        return format_html('<a href="/api/products/{}/download/">ダウンロード</a>', product.pk)

    @admin.action(description="論理削除")
    def soft_delete(self, request, queryset):
        queryset.soft_delete()

    @admin.action(description="復元")
    def restore(self, request, queryset):
        queryset.restore()


admin.site.register(Category)
