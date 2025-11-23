from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu, name='menu'),
    path('meal/<int:meal_id>/', views.meal_detail, name='meal_detail'),
    path('meal/<int:meal_id>/order/', views.create_order, name='create_order'),
    path('order/<int:order_id>/', views.order_summary, name='order_summary'),
 ]