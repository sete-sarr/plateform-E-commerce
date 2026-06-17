from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.http import JsonResponse
from .models import Cart, CartItem
from products.models import Product
from .forms import CheckoutForm
from orders.models import Order, OrderItem
from payments.models import Payment
import uuid
import random

class CartView(LoginRequiredMixin, View):
    """Display shopping cart"""
    template_name = 'cart/cart.html'
    
    def get(self, request):
        try:
            cart = Cart.objects.get(user=request.user)
        except Cart.DoesNotExist:
            cart = Cart.objects.create(user=request.user)
        
        context = {
            'cart': cart,
            'cart_items': cart.items.all(),
            'cart_total': cart.get_cart_total,
            'cart_count': cart.get_cart_item_count,
        }
        return render(request, self.template_name, context)

class AddToCartView(LoginRequiredMixin, View):
    """Add product to cart"""
    
    def post(self, request, product_id):
        product = get_object_or_404(Product, id=product_id, is_active=True)
        quantity = int(request.POST.get('quantity', 1))
        
        try:
            cart = Cart.objects.get(user=request.user)
        except Cart.DoesNotExist:
            cart = Cart.objects.create(user=request.user)
        
        # Check if product already in cart
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity}
        )
        
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
        
        messages.success(request, f'{product.name} added to cart!')
        next_url = request.GET.get('next', 'products:product_list')
        return redirect(next_url)

class UpdateCartView(LoginRequiredMixin, View):
    """Update cart item quantity"""
    
    def post(self, request, item_id):
        cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity <= 0:
            cart_item.delete()
            messages.success(request, 'Item removed from cart!')
        else:
            cart_item.quantity = quantity
            cart_item.save()
            messages.success(request, 'Cart updated!')
        
        return redirect('cart')

class RemoveFromCartView(LoginRequiredMixin, View):
    """Remove item from cart"""
    
    def post(self, request, item_id):
        cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
        product_name = cart_item.product.name
        cart_item.delete()
        messages.success(request, f'{product_name} removed from cart!')
        return redirect('cart')

class CheckoutView(LoginRequiredMixin, View):
    """Checkout and create order"""
    template_name = 'cart/checkout.html'
    
    def get(self, request):
        try:
            cart = Cart.objects.get(user=request.user)
        except Cart.DoesNotExist:
            return redirect('cart:cart')
        
        if cart.items.count() == 0:
            messages.error(request, 'Your cart is empty!')
            return redirect('cart:cart')
        
        form = CheckoutForm()
        context = {
            'form': form,
            'cart': cart,
            'cart_items': cart.items.all(),
            'cart_total': cart.get_cart_total,
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        try:
            cart = Cart.objects.get(user=request.user)
        except Cart.DoesNotExist:
            return redirect('cart:cart')
        
        if cart.items.count() == 0:
            messages.error(request, 'Your cart is empty!')
            return redirect('cart:cart')
        
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Create order
            order_number = f"ORD{random.randint(100000, 999999)}"
            order = Order.objects.create(
                user=request.user,
                order_number=order_number,
                total_price=cart.get_cart_total,
                shipping_address=form.cleaned_data['shipping_address'],
                shipping_city=form.cleaned_data['shipping_city'],
                shipping_state=form.cleaned_data['shipping_state'],
                shipping_postal_code=form.cleaned_data['shipping_postal_code'],
                shipping_country=form.cleaned_data['shipping_country'],
                notes=form.cleaned_data.get('notes', ''),
                status='pending'
            )
            
            # Create order items
            for cart_item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    quantity=cart_item.quantity,
                    price=cart_item.product.get_current_price
                )
            
            # Create payment record
            Payment.objects.create(
                order=order,
                transaction_id=f"TXN{uuid.uuid4().hex[:12].upper()}",
                amount=order.total_price,
                payment_method='cod',
                status='pending'
            )
            
            # Clear cart
            cart.items.all().delete()
            
            messages.success(request, f'Order placed successfully! Order number: {order_number}')
            return redirect('orders:order_detail', order_number=order_number)
        
        context = {
            'form': form,
            'cart': cart,
            'cart_items': cart.items.all(),
            'cart_total': cart.get_cart_total,
        }
        return render(request, self.template_name, context)

class ClearCartView(LoginRequiredMixin, View):
    """Clear entire cart"""
    
    def post(self, request):
        try:
            cart = Cart.objects.get(user=request.user)
            cart.items.all().delete()
            messages.success(request, 'Cart cleared!')
        except Cart.DoesNotExist:
            pass
        
        return redirect('cart:cart')

