from django import forms
from orders.models import Order

class CartItemQuantityForm(forms.Form):
    quantity = forms.IntegerField(
        min_value=1,
        max_value=1000,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'style': 'width: 70px;'})
    )

class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['shipping_address', 'shipping_city', 'shipping_state', 'shipping_postal_code', 'shipping_country', 'notes']
        widgets = {
            'shipping_address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Shipping Address', 'rows': 3}),
            'shipping_city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City'}),
            'shipping_state': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'State'}),
            'shipping_postal_code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Postal Code'}),
            'shipping_country': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Country'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Order Notes (optional)', 'rows': 3}),
        }
