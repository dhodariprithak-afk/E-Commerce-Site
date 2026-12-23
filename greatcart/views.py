from django.shortcuts import render
from django.db.models import Count, Q
from category.models import Category
from store.models import Product

def home(request):
    products = Product.objects.filter(is_available=True).select_related('category').order_by('-created_date')[:8]
    categories = Category.objects.annotate(
        product_count=Count('product', filter=Q(product__is_available=True))
    ).filter(product_count__gt=0)
    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'home.html', context)