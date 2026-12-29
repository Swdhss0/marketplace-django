from .models import Transfer
from .stripe_client import client


def send_transfers(order, payment_intent_id):
    pending = Transfer.objects.filter(order_item__order=order, status="pending").select_related("seller")
    if not pending:
        return
    charge = client().v1.payment_intents.retrieve(payment_intent_id).latest_charge
    for transfer in pending:
        result = client().v1.transfers.create(
            {
                "amount": transfer.amount,
                "currency": "jpy",
                "destination": transfer.seller.stripe_account_id,
                "source_transaction": charge,
                "transfer_group": f"order-{order.pk}",
            },
            {"idempotency_key": f"transfer-{transfer.pk}"},
        )
        transfer.stripe_transfer_id = result.id
        transfer.status = "sent"
        transfer.save(update_fields=["stripe_transfer_id", "status"])
