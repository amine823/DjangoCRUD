from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('destinations/', views.destination_list, name='destination_list'),
    path('destinations/ajouter/', views.destination_create, name='destination_create'),
    path('destinations/modifier/<int:pk>/', views.destination_update, name='destination_update'),
    path('destinations/supprimer/<int:pk>/', views.destination_delete, name='destination_delete'),
]
