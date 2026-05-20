from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model

from .serializers import (
    CustomTokenObtainPairSerializer,
    UserSerializer,
    RegisterSerializer,
    ChangePasswordSerializer,
)

User = get_user_model()


# ── Auth ──────────────────────────────────────────────────────────────────────
class LoginView(TokenObtainPairView):
    """POST /api/auth/login/  → { access, refresh, user }"""
    serializer_class = CustomTokenObtainPairSerializer
    permission_classes = [permissions.AllowAny]


class RegisterView(generics.CreateAPIView):
    """POST /api/auth/register/"""
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {'message': 'Account created successfully.', 'user': UserSerializer(user).data},
            status=status.HTTP_201_CREATED
        )


class MeView(APIView):
    """GET /api/auth/me/  → current user profile"""
    def get(self, request):
        return Response(UserSerializer(request.user).data)

    def patch(self, request):
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class ChangePasswordView(APIView):
    """POST /api/auth/change-password/"""
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user
        if not user.check_password(serializer.validated_data['old_password']):
            return Response({'old_password': 'Incorrect password.'}, status=status.HTTP_400_BAD_REQUEST)
        user.set_password(serializer.validated_data['new_password'])
        user.save()
        return Response({'message': 'Password changed successfully.'})


# ── Users ─────────────────────────────────────────────────────────────────────
class UserListView(generics.ListAPIView):
    """GET /api/users/  → list all users (admin only)"""
    serializer_class = UserSerializer
    queryset = User.objects.all().order_by('first_name', 'username')
    permission_classes = [permissions.IsAdminUser]


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    """GET/PATCH/DELETE /api/users/<id>/"""
    serializer_class = UserSerializer
    queryset = User.objects.all()
    permission_classes = [permissions.IsAdminUser]


# ── Health check ──────────────────────────────────────────────────────────────
class HealthView(APIView):
    """GET /api/health/  → { status: ok }  (no auth required)"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        import django
        return Response({
            'status': 'ok',
            'version': '1.0.0',
            'django_version': django.__version__,
            'total_users': User.objects.count(),
        })
