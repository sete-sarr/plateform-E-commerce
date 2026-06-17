from django.db import models
from django.contrib.auth.models import User
from products.models import Product

class Cart(models.Model):
    """Shopping cart for each user"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'carts'
        verbose_name = 'Cart'
        verbose_name_plural = 'Carts'
    
    def __str__(self):
        return f"Cart of {self.user.username}"
    
    @property
    def get_cart_total(self):
        """Calculate total cart value"""
        total = sum([item.get_item_total for item in self.items.all()])
        return total
    
    @property
    def get_cart_item_count(self):
        """Get total number of items in cart"""
        return sum([item.quantity for item in self.items.all()])


class CartItem(models.Model):
    """Individual items in the cart"""
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'cart_items'
        verbose_name = 'Cart Item'
        verbose_name_plural = 'Cart Items'
        unique_together = ['cart', 'product']
    
    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
    
    @property
    def get_item_total(self):
        """Get total price for this item"""
        return self.product.get_current_price * self.quantity
