from django.urls import path
from . import views


app_name = 'clients'


urlpatterns = [
    path('create_client/', views.ClientCreateView.as_view(), name='create_client'),
]