from django.contrib import admin, messages
from stripe import StripeError

from common.admin import ReadOnlyAdmin

from .models import Payout, SellerAccount, StripeEvent, Transfer
from .stripe_client import client
from .transfers import send_transfers

admin.site.register(SellerAccount)
admin.site.register([Payout, StripeEvent], ReadOnlyAdmin)


@admin.register(Transfer)
class TransferAdmin(ReadOnlyAdmin):
    list_display = ["id", "seller", "amount", "status"]
    actions = ["retry"]

    @admin.action(description="未送金を再実行")
    def retry(self, request, queryset):
        orders = {t.order_item.order for t in queryset.filter(status="pending")}
        for order in orders:
            try:
                session = client().v1.checkout.sessions.retrieve(order.stripe_session_id)
                send_transfers(order, session.payment_intent)
            except StripeError:
                self.message_user(request, f"注文{order.pk}の送金に失敗しました。", messages.ERROR)
