from django.shortcuts import render
from .models import Product, Customer, Stock, Sales


def dashboard(request):
    context = {
        "total_products": Product.objects.count(),
        "total_customers": Customer.objects.count(),
        "total_stock": Stock.objects.count(),
        "total_sales": Sales.objects.count(),
        "sales": Sales.objects.all().order_by("-id")[:5],
    }
    return render(request, "store/dashboard.html", context)


def products(request):
    products = Product.objects.all()
    return render(request, "store/products.html", {
        "products": products
    })


def customers(request):
    customers = Customer.objects.all()
    return render(request, "store/customers.html", {
        "customers": customers
    })


def stocks(request):
    stocks = Stock.objects.all()
    return render(request, "store/stocks.html", {
        "stocks": stocks
    })


def sales(request):
    sales = Sales.objects.all().order_by("-id")
    return render(request, "store/sales.html", {
        "sales": sales
    })