from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response

from .models import UserRequest
from .serializers import UserRequestSerializer

# User sends a request
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_request(request):
    serializer = UserRequestSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response({"message": "Request submitted successfully"})
    return Response(serializer.errors, status=400)


# Manager reviews a request
@api_view(['POST'])
@permission_classes([IsAdminUser])
def review_request(request, request_id):
    try:
        req = UserRequest.objects.get(id=request_id)
    except UserRequest.DoesNotExist:
        return Response({"error": "Request not found"}, status=404)

    decision = request.data.get("decision")
    if decision not in ["approved", "rejected"]:
        return Response({"error": "Invalid decision"}, status=400)

    req.status = decision
    req.reviewed_by = request.user
    req.save()

    return Response({"message": f"Request {decision} successfully"})
