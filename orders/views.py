from django.shortcuts import render, get_object_or_404
from django.views import View
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Order, OrderItem
from reviews.models import Review
from reviews.forms import ReviewForm

class OrderListView(LoginRequiredMixin, ListView):
    """List user's orders"""
    model = Order
    template_name = 'orders/order_list.html'
    context_object_name = 'orders'
    paginate_by = 10
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created_at')

class OrderDetailView(LoginRequiredMixin, View):
    """Display order details"""
    template_name = 'orders/order_detail.html'
    
    def get(self, request, order_number):
        order = get_object_or_404(Order, order_number=order_number)
        
        # Check if user owns this order or is admin
        if order.user != request.user and not request.user.is_staff:
            from django.http import HttpResponseForbidden
            return HttpResponseForbidden("You don't have permission to view this order.")
        
        order_items = order.items.all()
        context = {
            'order': order,
            'order_items': order_items,
            'payment': order.payment if hasattr(order, 'payment') else None,
        }
        return render(request, self.template_name, context)

class AllOrdersView(UserPassesTestMixin, ListView):
    """List all orders (admin only)"""
    model = Order
    template_name = 'orders/all_orders.html'
    context_object_name = 'orders'
    paginate_by = 20
    
    def test_func(self):
        return self.request.user.is_staff or (hasattr(self.request.user, 'profile') and self.request.user.profile.is_admin)
    
    def get_queryset(self):
        return Order.objects.all().order_by('-created_at')

class OrderStatusUpdateView(UserPassesTestMixin, View):
    """Update order status (admin only)"""
    
    def test_func(self):
        return self.request.user.is_staff or (hasattr(self.request.user, 'profile') and self.request.user.profile.is_admin)
    
    def post(self, request, order_number):
        order = get_object_or_404(Order, order_number=order_number)
        status = request.POST.get('status')
        
        if status in dict(Order._meta.get_field('status').choices):
            order.status = status
            order.save()
            return render(request, 'orders/order_detail.html', {'order': order})
        
        return render(request, 'orders/order_detail.html', {'order': order})

