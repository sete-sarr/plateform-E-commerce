from django.shortcuts import render
from django.views import View
from django.views.generic import ListView, DetailView
from .models import Category
from products.models import Product

class CategoryListView(ListView):
    """Display all categories"""
    model = Category
    template_name = 'categories/category_list.html'
    context_object_name = 'categories'

class CategoryProductsView(View):
    """Display products in a specific category"""
    template_name = 'categories/category_products.html'
    
    def get(self, request, slug):
        category = Category.objects.get(slug=slug)
        products = Product.objects.filter(category=category, is_active=True)
        
        # Search within category
        search = request.GET.get('search', '')
        if search:
            from django.db.models import Q
            products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))
        
        context = {
            'category': category,
            'products': products,
            'product_count': products.count(),
        }
        return render(request, self.template_name, context)

