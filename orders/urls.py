from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('', views.OrderListView.as_view(), name='order_list'),
    path('order/<str:order_number>/', views.OrderDetailView.as_view(), name='order_detail'),
    path('all/', views.AllOrdersView.as_view(), name='all_orders'),
    path('order/<str:order_number>/update_status/', views.OrderStatusUpdateView.as_view(), name='order_status_update'),
]
