from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from django.contrib.auth import authenticate, login, logout
from .serializers import UserSerializer
from .models import User
from django.core.mail import send_mail
from django.conf import settings
import random, string

# User registration
@api_view(['POST'])
def register_user(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(role='user')
        return Response({'message': 'User registered successfully'})
    return Response(serializer.errors, status=400)

# Login
@api_view(['POST'])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)
    if user:
        login(request, user)
        return Response({'message': 'Logged in', 'role': user.role})
    return Response({'error': 'Invalid credentials'}, status=400)

# Logout
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    logout(request)
    return Response({'message': 'Logged out successfully'})

# Admin creates manager
@api_view(['POST'])
@permission_classes([IsAdminUser])
def create_manager(request):
    email = request.data.get('email')
    username = request.data.get('username')

    if not email or not username:
        return Response({"error": "Email and username are required."}, status=400)

    # generate random password
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=10))

    # create manager user
    manager = User.objects.create_user(
        username=username,
        email=email,
        password=password,
        role='manager'
    )

    # send login info by email
    send_mail(
        'Manager Account Created',
        f'Your manager account has been created.\n\nUsername: {username}\nPassword: {password}',
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=True,   # avoid crashing if email not configured
    )

    # return password ALSO in API response for development
    return Response({
        'message': f'Manager created successfully',
        'username': username,
        'password': password,   # returned so you can login using Postman
        'email_sent_to': email
    })

