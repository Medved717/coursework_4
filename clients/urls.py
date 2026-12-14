from django.urls import path
from . import views
from .apps import ClientConfig

app_name = ClientConfig.name

urlpatterns = [
    path('create_client/', views.ClientCreateView.as_view(), name='create_client'),
    path('list_clients/', views.ClientListView.as_view(), name='list_clients'),
    path('update_client/<int:pk>/', views.ClientUpdateView.as_view(), name='update_client'),
    path('detail_client/<int:pk>/', views.ClientDetailView.as_view(), name='detail_client'),
    path('delete_client/<int:pk>/', views.ClientDeleteView.as_view(), name='delete_client'),
]
