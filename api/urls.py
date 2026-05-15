from django.urls import path
from . import views

urlpatterns = [
    path('', views.root),
    path('health/', views.health),
    path('items/', views.item_list),
    path('items/<uuid:pk>/', views.item_detail),
]
