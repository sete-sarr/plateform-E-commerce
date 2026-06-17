# 🚀 Quick Start Guide - EZShop E-Commerce Platform

## Installation & First Run

### Step 1: Prepare the Project
```bash
cd c:\Users\salam\Desktop\E_COMMERCE
```

### Step 2: Create and Activate Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install django pillow
```

### Step 4: Initialize Database
```bash
python manage.py migrate
```

### Step 5: Create Admin Account
```bash
python manage.py createsuperuser
```
Follow the prompts:
- Username: `admin`
- Email: `admin@example.com`
- Password: Choose a secure password

### Step 6: Populate Sample Data (Optional)
```bash
python manage.py populate_db
```
This creates:
- Sample categories (Electronics, Clothing, Books, Home & Kitchen, Sports)
- Sample products with images
- Demo admin user (admin / admin123456) if you want to skip the manual creation

### Step 7: Start Development Server
```bash
python manage.py runserver
```

### Step 8: Access the Application
- **Homepage:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/
- **Dashboard:** http://127.0.0.1:8000/dashboard/

## 📝 Default Test Credentials

If you used `populate_db` command:
- **Username:** admin
- **Password:** admin123456

## 🛍️ Testing the Application

### 1. Browse Products
- Visit http://127.0.0.1:8000/
- Click on products or categories to explore

### 2. Register a New Account
- Click "Register" in the navbar
- Create a new customer account

### 3. Add Products to Cart
- View any product
- Click "Add to Cart"
- Manage your cart at http://127.0.0.1:8000/cart/

### 4. Checkout
- Click "Proceed to Checkout"
- Fill in shipping information
- Complete the order

### 5. Admin Functions
- Login to admin panel at http://127.0.0.1:8000/admin/
- View/manage:
  - Products
  - Categories
  - Orders
  - Users
  - Reviews
  - Payments

### 6. User Dashboard
- Login as a customer
- View your profile and order history
- Leave product reviews

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'PIL'"
**Solution:** Install Pillow
```bash
pip install pillow
```

### Issue: Database errors
**Solution:** Reset database and migrations
```bash
python manage.py migrate --fake
python manage.py migrate --reset
python manage.py migrate
```

### Issue: Static files not loading
**Solution:** Collect and ensure static directory exists
```bash
python manage.py collectstatic
mkdir static  # if doesn't exist
```

### Issue: Images not uploading
**Solution:** Ensure media directory exists
```bash
mkdir media
chmod 755 media
```

## 📱 Features to Try

1. **Search & Filter:** Use the search bar and category filters on the products page
2. **Product Details:** Click on a product to view full details, reviews, and related products
3. **Reviews:** Leave a review on any product (login required)
4. **Order Tracking:** View your order status in your profile
5. **Admin Dashboard:** View sales analytics and order statistics
6. **Product Management:** Create, edit, and delete products from the admin panel

## 🎨 Customization

### Change Colors
Edit `templates/base.html` and modify the CSS variables:
```css
:root {
    --primary-color: #2563eb;      /* Change this */
    --secondary-color: #0f172a;    /* Or this */
}
```

### Add Your Logo
Replace "EZShop" in `templates/base.html` navbar with your own logo/branding

### Configure Email
Update `E_COMMERCE/settings.py` with your email configuration for order notifications

## 📊 Database Models

The application includes 7 main models:
1. **Product** - Product inventory
2. **Category** - Product categories
3. **UserProfile** - Extended user information
4. **Cart** / **CartItem** - Shopping cart management
5. **Order** / **OrderItem** - Order tracking
6. **Payment** - Payment tracking
7. **Review** - Product reviews

## 🚀 Deployment Checklist

Before deploying to production:
- [ ] Set `DEBUG = False` in settings.py
- [ ] Update `ALLOWED_HOSTS` with your domain
- [ ] Use environment variables for `SECRET_KEY`
- [ ] Switch to production database (PostgreSQL recommended)
- [ ] Configure proper logging
- [ ] Set up SSL/HTTPS
- [ ] Configure email for notifications
- [ ] Collect static files
- [ ] Set up backups

## 📞 Support

For issues or questions:
1. Check the README.md for detailed documentation
2. Review Django documentation: https://docs.djangoproject.com/
3. Check Django models and views for implementation details

## 📄 File Structure

Important files to know:
- `E_COMMERCE/settings.py` - Main configuration
- `E_COMMERCE/urls.py` - URL routing
- `templates/base.html` - Main template with styling
- `products/models.py` - Product data models
- `users/models.py` - User profile models
- `cart/models.py` - Shopping cart models

---

**✅ You're all set! Start exploring EZShop!**
