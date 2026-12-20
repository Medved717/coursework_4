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
    path('list_users/', views.UserListView.as_view(), name='list_users'),
    path('block_mailing/<int:pk>/', views.BlockUserView.as_view(), name='block_user'),

]
