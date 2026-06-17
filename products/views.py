from django.shortcuts import render, get_object_or_404
from django.views import View
from django.views.generic import ListView, DetailView
from django.db.models import Q, Avg
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.http import HttpResponseForbidden
from .models import Product
from .forms import ProductSearchForm
from categories.models import Category
from reviews.models import Review
from .forms import ProductForm

class ProductListView(ListView):
    """Display list of all products with search and filter"""
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True)
        
        # Search
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(Q(name__icontains=search) | Q(description__icontains=search))
        
        # Category filter
        category = self.request.GET.get('category', '')
        if category:
            queryset = queryset.filter(category__slug=category)
        
        # Price filter
        min_price = self.request.GET.get('min_price', '')
        max_price = self.request.GET.get('max_price', '')
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        
        # Sort
        sort = self.request.GET.get('sort', '-created_at')
        queryset = queryset.order_by(sort)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['form'] = ProductSearchForm(self.request.GET)
        context['featured_products'] = Product.objects.filter(is_featured=True, is_active=True)[:6]
        return context

class ProductDetailView(DetailView):
    """Display detailed product information"""
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.get_object()
        context['reviews'] = product.reviews.all()[:5]
        context['average_rating'] = product.reviews.aggregate(Avg('rating'))['rating__avg'] or 0
        context['related_products'] = Product.objects.filter(
            category=product.category,
            is_active=True
        ).exclude(id=product.id)[:4]
        return context

class FeaturedProductsView(ListView):
    """Display featured products"""
    model = Product
    template_name = 'products/featured_products.html'
    context_object_name = 'products'
    paginate_by = 12
    
    def get_queryset(self):
        return Product.objects.filter(is_featured=True, is_active=True).order_by('-created_at')

class ProductCreateView(LoginRequiredMixin, UserPassesTestMixin, View):
    """Create a new product (admin only)"""
    template_name = 'products/product_form.html'
    
    def test_func(self):
        return self.request.user.is_staff or (hasattr(self.request.user, 'profile') and self.request.user.profile.is_admin)
    
    def get(self, request):
        form = ProductForm()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product created successfully!')
            return render(request, 'products/product_list.html')
        return render(request, self.template_name, {'form': form})

class ProductUpdateView(LoginRequiredMixin, UserPassesTestMixin, View):
    """Update product details (admin only)"""
    template_name = 'products/product_form.html'
    
    def test_func(self):
        return self.request.user.is_staff or (hasattr(self.request.user, 'profile') and self.request.user.profile.is_admin)
    
    def get(self, request, slug):
        product = get_object_or_404(Product, slug=slug)
        form = ProductForm(instance=product)
        return render(request, self.template_name, {'form': form, 'product': product})
    
    def post(self, request, slug):
        product = get_object_or_404(Product, slug=slug)
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return render(request, 'products/product_detail.html', {'product': product})
        return render(request, self.template_name, {'form': form, 'product': product})

class ProductDeleteView(LoginRequiredMixin, UserPassesTestMixin, View):
    """Delete product (admin only)"""
    
    def test_func(self):
        return self.request.user.is_staff or (hasattr(self.request.user, 'profile') and self.request.user.profile.is_admin)
    
    def post(self, request, slug):
        product = get_object_or_404(Product, slug=slug)
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return render(request, 'products/product_list.html')

