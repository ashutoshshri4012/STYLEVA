from django.contrib import admin
from .models import Product, Customer, Stock, Sales

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price')
    search_fields = ('name', 'category')

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'city')
    search_fields = ('name', 'phone', 'city')

@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'quantity')

@admin.register(Sales)
class SalesAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'customer', 'quantity', 'sale_date', 'total_amount')
