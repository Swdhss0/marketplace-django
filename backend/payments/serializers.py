from rest_framework import serializers

from .models import Payout


class PayoutSerializer(serializers.ModelSerializer):
    amount = serializers.IntegerField(min_value=1)

    class Meta:
        model = Payout
        fields = ["id", "amount", "status"]
        read_only_fields = ["status"]
