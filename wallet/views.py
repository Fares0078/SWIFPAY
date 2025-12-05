from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from .models import Wallet, Transaction, VIPRequest, SignalAccessRequest
from .serializers import *

# ----------------------------
# USER ACTIONS (with faille)
# ----------------------------

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_wallet(request):
    wallet = request.user.wallet
    return Response(WalletSerializer(wallet).data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_transaction(request):
    # ❌ FAILLE: we trust ALL incoming fields
    serializer = TransactionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()  # ❌ user can override "user", "status", anything
        return Response({"message": "Transaction submitted"})
    return Response(serializer.errors, status=400)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def request_vip(request):
    serializer = VIPRequestSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()  # ❌ user can force "status": "approved"
        return Response({"message": "VIP request submitted"})
    return Response(serializer.errors, status=400)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def request_signal_access(request):
    serializer = SignalAccessSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()  # ❌ user can force approval
        return Response({"message": "Signal request submitted"})
    return Response(serializer.errors, status=400)
