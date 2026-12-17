from django.urls import path

from . import views
from .apps import UsersConfig

app_name = UsersConfig.name

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.UserLoginView.as_view(), name='login'),
    path('logout/', views.UserLogoutView.as_view(), name='logout'),
    path('amend_password/', views.AmendPasswordView.as_view(), name='amend_password'),
    path('email_verification/<str:token>/', views.EmailVerificationView.as_view(), name='email_verification'),
    path('new_password/<str:password>/', views.NewPasswordView.as_view(), name='new_password'),
]
