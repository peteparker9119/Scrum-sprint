from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from . import views

urlpatterns = [
    # Health
    path('health/',                views.HealthView.as_view(),          name='health'),

    # Auth
    path('auth/login/',            views.LoginView.as_view(),           name='login'),
    path('auth/register/',         views.RegisterView.as_view(),        name='register'),
    path('auth/refresh/',          TokenRefreshView.as_view(),          name='token_refresh'),
    path('auth/me/',               views.MeView.as_view(),              name='me'),
    path('auth/change-password/',  views.ChangePasswordView.as_view(),  name='change_password'),

    # Users
    path('users/',                 views.UserListView.as_view(),        name='user_list'),
    path('users/<int:pk>/',        views.UserDetailView.as_view(),      name='user_detail'),
]
