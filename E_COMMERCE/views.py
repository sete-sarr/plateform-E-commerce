from django.shortcuts import render
from django.views import View
from django.db.models import Sum, Count
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from products.models import Product
from categories.models import Category
from orders.models import Order, OrderItem
from users.models import UserProfile
from reviews.models import Review

class HomeView(View):
    """Home page"""
    template_name = 'home.html'
    
    def get(self, request):
        featured_products = Product.objects.filter(is_featured=True, is_active=True)[:8]
        latest_products = Product.objects.filter(is_active=True).order_by('-created_at')[:8]
        categories = Category.objects.all()
        
        context = {
            'featured_products': featured_products,
            'latest_products': latest_products,
            'categories': categories,
            'total_products': Product.objects.filter(is_active=True).count(),
            'total_customers': UserProfile.objects.filter(role='customer').count(),
        }
        return render(request, self.template_name, context)

class DashboardView(UserPassesTestMixin, View):
    """Admin dashboard"""
    template_name = 'dashboard.html'
    
    def test_func(self):
        return self.request.user.is_staff or (hasattr(self.request.user, 'profile') and self.request.user.profile.is_admin)
    #  def handle_no_permission(self):
    #     return redirect('home')    
    
    def get(self, request):
        # Calculate statistics
        total_sales = Order.objects.aggregate(Sum('total_price'))['total_price__sum'] or 0
        total_orders = Order.objects.count()
        total_users = UserProfile.objects.count()
        total_products = Product.objects.count()
        
        # Order status breakdown
        orders_pending = Order.objects.filter(status='pending').count()
        orders_processing = Order.objects.filter(status='processing').count()
        orders_shipped = Order.objects.filter(status='shipped').count()
        orders_delivered = Order.objects.filter(status='delivered').count()
        
        # Recent orders
        recent_orders = Order.objects.all().order_by('-created_at')[:10]
        
        top_products = OrderItem.objects.values('product__name').annotate(
          total_quantity=Sum('quantity'),
          total_revenue=Sum('price')
       ).order_by('-total_revenue')[:5]
        
        # Sales by month (last 6 months)
        from django.db.models.functions import TruncMonth
        from django.utils import timezone
        from datetime import timedelta
        
        six_months_ago = timezone.now() - timedelta(days=180)
        monthly_sales = Order.objects.filter(created_at__gte=six_months_ago).annotate(
            month=TruncMonth('created_at')
        ).values('month').annotate(
            total_sales=Sum('total_price'),
            total_orders=Count('id')
        ).order_by('month')
        
        context = {
            'total_sales': total_sales,
            'total_orders': total_orders,
            'total_users': total_users,
            'total_products': total_products,
            'orders_pending': orders_pending,
            'orders_processing': orders_processing,
            'orders_shipped': orders_shipped,
            'orders_delivered': orders_delivered,
            'recent_orders': recent_orders,
            'top_products': top_products,
            'monthly_sales': monthly_sales,
        }
        return render(request, self.template_name, context)

class AboutView(View):
    """About page"""
    template_name = 'about.html'
    
    def get(self, request):
        return render(request, self.template_name)

class ContactView(View):
    """Contact page"""
    template_name = 'contact.html'
    
    def get(self, request):
        return render(request, self.template_name)
    
    def post(self, request):
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        subject = request.POST.get('subject', '')
        message = request.POST.get('message', '')
        
        # In a real app, you would send this via email
        # For now, just display a success message
        from django.contrib import messages
        messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
        return render(request, self.template_name)
