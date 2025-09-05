
from django.urls import path
from . import views

urlpatterns = [
    path("user-info/", views.UserInfoView.as_view(), name="user-info"),
    path('register/', views.RegisterView.as_view(), name='auth_register'),
    path("login/", views.LoginView.as_view(), name="user-login"),
    path("logout/", views.LogoutView.as_view(), name="user-logout"),
    path("refresh/", views.CookieTokenRefreshView.as_view(), name="token-refresh"),
]