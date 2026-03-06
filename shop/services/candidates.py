from django.db import models
from shop.models import Product


def get_candidates(query=None, category=None, limit=20):
    products = Product.objects.all()
    
    if category:
        products = products.filter(category__icontains=category)
    
    if query:
        products = products.filter(
            models.Q(name__icontains=query) | 
            models.Q(description__icontains=query)
        )
    
    return products[:limit]


def get_all_products(limit=50):
    return Product.objects.all()[:limit]
