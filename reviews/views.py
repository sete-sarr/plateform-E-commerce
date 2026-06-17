from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from .models import Review
from .forms import ReviewForm
from products.models import Product

class AddReviewView(LoginRequiredMixin, View):
    """Add or update product review"""
    
    def post(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        form = ReviewForm(request.POST)
        
        if form.is_valid():
            # Check if user already reviewed
            existing_review = Review.objects.filter(user=request.user, product=product).first()
            
            if existing_review:
                # Update existing review
                existing_review.rating = form.cleaned_data['rating']
                existing_review.comment = form.cleaned_data['comment']
                existing_review.save()
                messages.success(request, 'Your review has been updated!')
            else:
                # Create new review
                review = form.save(commit=False)
                review.user = request.user
                review.product = product
                review.save()
                messages.success(request, 'Thank you for your review!')
        else:
            messages.error(request, 'Error submitting review!')
        
        return redirect('product_detail', slug=product.slug)

class ProductReviewsView(View):
    """Display all reviews for a product"""
    template_name = 'reviews/product_reviews.html'
    
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        reviews = Review.objects.filter(product=product).order_by('-created_at')
        
        context = {
            'product': product,
            'reviews': reviews,
            'total_reviews': reviews.count(),
        }
        return render(request, self.template_name, context)

class DeleteReviewView(LoginRequiredMixin, View):
    """Delete user's own review"""
    
    def post(self, request, review_id):
        review = get_object_or_404(Review, id=review_id)
        
        # Check if user owns this review
        if review.user != request.user and not request.user.is_staff:
            messages.error(request, "You don't have permission to delete this review!")
            return redirect('product_detail', slug=review.product.slug)
        
        product_slug = review.product.slug
        review.delete()
        messages.success(request, 'Review deleted!')
        return redirect('product_detail', slug=product_slug)

