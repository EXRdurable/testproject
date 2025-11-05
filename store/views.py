from django.shortcuts import render
from .models import Product

def home(request):
    products = Product.objects.filter(in_stock=True)
    return render(request, "home.html", {"products": products})

def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, "product_detail.html", {"product": product})
