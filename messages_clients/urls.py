from django.urls import path
from . import views
from .apps import MessageConfig

app_name = MessageConfig.name

urlpatterns = [
    path('create_message/', views.MessageCreateView.as_view(), name='create_message'),
    path('list_messages/', views.MessageListView.as_view(), name='list_messages'),
    path('update_message/<int:pk>/', views.MessageUpdateView.as_view(), name='update_message'),
    path('detail_message/<int:pk>/', views.MessageDetailView.as_view(), name='detail_message'),
    path('delete_message/<int:pk>/', views.MessageDeleteView.as_view(), name='delete_message'),
]