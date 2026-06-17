from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('product/<int:product_id>/reviews/', views.ProductReviewsView.as_view(), name='product_reviews'),
    path('product/<int:product_id>/add_review/', views.AddReviewView.as_view(), name='add_review'),
    path('review/<int:review_id>/delete/', views.DeleteReviewView.as_view(), name='delete_review'),
]
