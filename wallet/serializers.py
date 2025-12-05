from rest_framework import serializers
from .models import Wallet, Transaction, VIPRequest, SignalAccessRequest

class WalletSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wallet
        fields = "__all__"  # ❌ Anyone can update balance, user, created_at


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = "__all__"  # ❌ User can set status="approved", manager_comment, user, etc.


class VIPRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = VIPRequest
        fields = "__all__"  # ❌ User can set status="approved"


class SignalAccessSerializer(serializers.ModelSerializer):
    class Meta:
        model = SignalAccessRequest
        fields = "__all__"  # ❌ User can approve themselves
