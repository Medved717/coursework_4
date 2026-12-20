from django.urls import path
from . import views
from .apps import MailingsConfig

app_name = MailingsConfig.name

urlpatterns = [
    path('create_mailing/', views.MailingsCreateView.as_view(), name='create_mailing'),
    path('list_mailings/', views.MailingsListView.as_view(), name='list_mailings'),
    path('update_mailing/<int:pk>/', views.MailingsUpdateView.as_view(), name='update_mailing'),
    path('detail_mailing/<int:pk>/', views.MailingsDetailView.as_view(), name='detail_mailing'),
    path('delete_mailing/<int:pk>/', views.MailingsDeleteView.as_view(), name='delete_mailing'),
    path('send_mailings/<int:pk>/', views.SendMailingsView.as_view(), name='send_mailings'),
    path('main_page/', views.MainTemplateView.as_view(), name='main_page'),
    path('block_mailing/<int:pk>/', views.BlockMailingView.as_view(), name='block_mailing'),
]
