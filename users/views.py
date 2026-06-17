from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db import transaction
from .models import UserProfile
from .forms import UserRegistrationForm, UserLoginForm, UserProfileForm
from cart.models import Cart
from orders.models import Order

class RegisterView(View):
    """User registration"""
    template_name = 'users/register.html'
    
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        form = UserRegistrationForm()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            first_name = form.cleaned_data.get('first_name', '')
            last_name = form.cleaned_data.get('last_name', '')
            
            # Check if user already exists
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already taken!')
                return render(request, self.template_name, {'form': form})
            
            if User.objects.filter(email=email).exists():
                messages.error(request, 'Email already registered!')
                return render(request, self.template_name, {'form': form})
            
            # Create user
            with transaction.atomic():
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    first_name=first_name,
                    last_name=last_name
                )
                
                # Create user profile
                UserProfile.objects.create(user=user, role='customer')
                
                # Create cart
                Cart.objects.create(user=user)
            
            messages.success(request, 'Registration successful! Please log in.')
            return redirect('users:login')
        
        return render(request, self.template_name, {'form': form})

class LoginView(View):
    """User login"""
    template_name = 'users/login.html'
    
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        form = UserLoginForm()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                next_url = request.GET.get('next', 'home')
                return redirect(next_url)
            else:
                messages.error(request, 'Invalid username or password!')
        
        return render(request, self.template_name, {'form': form})

class LogoutView(LoginRequiredMixin, View):
    """User logout"""
    
    def get(self, request):
        logout(request)
        messages.success(request, 'You have been logged out successfully!')
        return redirect('home')

class UserProfileView(LoginRequiredMixin, View):
    """View user profile"""
    template_name = 'users/profile.html'
    
    def get(self, request):
        user = request.user
        profile = user.profile if hasattr(user, 'profile') else None
        orders = Order.objects.filter(user=user).order_by('-created_at')
        
        context = {
            'user': user,
            'profile': profile,
            'orders': orders[:10],
            'total_orders': orders.count(),
            'total_spent': sum(order.total_price for order in orders),
        }
        return render(request, self.template_name, context)

class UserProfileEditView(LoginRequiredMixin, View):
    """Edit user profile"""
    template_name = 'users/profile_edit.html'
    
    def get(self, request):
        user = request.user
        profile = user.profile if hasattr(user, 'profile') else None
        form = UserProfileForm(instance=profile)
        return render(request, self.template_name, {'form': form, 'user': user})
    
    def post(self, request):
        user = request.user
        profile = user.profile if hasattr(user, 'profile') else None
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('users:user_profile')
        
        return render(request, self.template_name, {'form': form, 'user': user})

class UserListView(ListView):
    """List all users (admin only)"""
    model = User
    template_name = 'users/user_list.html'
    context_object_name = 'users'
    paginate_by = 20
    
    def get_queryset(self):
        return User.objects.all()

class UserDetailView(DetailView):
    """View user details (admin only)"""
    model = User
    template_name = 'users/user_detail.html'
    context_object_name = 'user'

