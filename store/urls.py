from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('products/', views.products, name='products'),
    path('customers/', views.customers, name='customers'),
    path('stocks/', views.stocks, name='stocks'),
    path('sales/', views.sales, name='sales'),
]