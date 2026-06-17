# 📁 EZShop Project File Structure Guide

## Complete Directory Tree

```
E_COMMERCE/                          # Django Project Root
│
├── manage.py                         # Django management script
├── db.sqlite3                        # SQLite database (auto-created)
│
├── E_COMMERCE/                       # Main Django Project Config
│   ├── __init__.py
│   ├── settings.py                   # Project settings (installed apps, DB, static files)
│   ├── urls.py                       # Main URL configuration
│   ├── views.py                      # Home, Dashboard, About, Contact views
│   ├── wsgi.py                       # WSGI configuration for deployment
│   └── asgi.py                       # ASGI configuration
│
├── users/                            # User Authentication App
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py                      # Admin UserProfile configuration
│   ├── apps.py                       # App config with signal registration
│   ├── forms.py                      # Registration, Login, Profile forms
│   ├── models.py                     # UserProfile model (extended user info)
│   ├── signals.py                    # Auto-create profile & cart on user creation
│   ├── urls.py                       # User URLs (register, login, profile)
│   └── views.py                      # Authentication & Profile views
│
├── products/                         # Product Management App
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── __init__.py
│   ├── management/
│   │   ├── __init__.py
│   │   └── commands/
│   │       ├── __init__.py
│   │       └── populate_db.py        # Management command for sample data
│   ├── __init__.py
│   ├── admin.py                      # Admin Product configuration
│   ├── apps.py
│   ├── forms.py                      # Product form, Search form
│   ├── models.py                     # Product model with pricing & stock
│   ├── urls.py                       # Product URLs (list, detail, CRUD)
│   └── views.py                      # Product views with search/filter
│
├── categories/                       # Category Management App
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py                      # Admin Category configuration
│   ├── apps.py
│   ├── models.py                     # Category model
│   ├── urls.py                       # Category URLs
│   └── views.py                      # Category views
│
├── cart/                             # Shopping Cart App
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py                      # Admin Cart configuration
│   ├── apps.py
│   ├── forms.py                      # Checkout form
│   ├── models.py                     # Cart & CartItem models
│   ├── urls.py                       # Cart URLs (view, add, checkout)
│   └── views.py                      # Cart management & checkout views
│
├── orders/                           # Order Management App
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py                      # Admin Order configuration
│   ├── apps.py
│   ├── models.py                     # Order & OrderItem models
│   ├── urls.py                       # Order URLs (list, detail)
│   └── views.py                      # Order views & admin views
│
├── payments/                         # Payment Tracking App
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py                      # Admin Payment configuration
│   ├── apps.py
│   ├── models.py                     # Payment model (transaction tracking)
│   └── urls.py
│
├── reviews/                          # Product Reviews App
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py                      # Admin Review configuration
│   ├── apps.py
│   ├── forms.py                      # Review form
│   ├── models.py                     # Review model (rating & comment)
│   ├── urls.py                       # Review URLs
│   └── views.py                      # Review create/delete views
│
├── templates/                        # HTML Templates
│   ├── base.html                     # Master template (navbar, sidebar, footer)
│   ├── home.html                     # Homepage with featured products
│   ├── dashboard.html                # Admin dashboard with analytics
│   ├── about.html                    # About page
│   ├── contact.html                  # Contact form page
│   │
│   ├── users/                        # User Templates
│   │   ├── login.html                # Login form
│   │   ├── register.html             # Registration form
│   │   ├── profile.html              # User profile view
│   │   └── profile_edit.html         # Profile editing
│   │
│   ├── products/                     # Product Templates
│   │   ├── product_list.html         # Product listing with filters
│   │   └── product_detail.html       # Detailed product view
│   │
│   ├── cart/                         # Shopping Cart Templates
│   │   ├── cart.html                 # Shopping cart view
│   │   └── checkout.html             # Checkout form
│   │
│   ├── orders/                       # Order Templates
│   │   ├── order_list.html           # Order history
│   │   └── order_detail.html         # Order details
│   │
│   ├── categories/                   # Category Templates
│   │   └── category_products.html    # Products in category
│   │
│   └── reviews/                      # Review Templates (minimal)
│
├── static/                           # Static Files Directory
│   ├── css/                          # (Ready for custom CSS)
│   ├── js/                           # (Ready for custom JS)
│   └── images/                       # (Ready for static images)
│
├── media/                            # User-uploaded media (auto-created)
│   ├── products/                     # Product images
│   ├── categories/                   # Category images
│   └── profile_pictures/             # User profile pictures
│
└── Documentation Files
    ├── README.md                     # Full project documentation
    ├── QUICKSTART.md                 # Quick setup guide (5 min)
    ├── ARCHITECTURE.md               # System design & patterns
    └── IMPLEMENTATION_COMPLETE.md    # What's been delivered

```

## 📄 Key Files Explained

### Configuration Files
| File | Purpose |
|------|---------|
| `E_COMMERCE/settings.py` | Django configuration (DB, installed apps, middleware, templates) |
| `E_COMMERCE/urls.py` | Main URL routing configuration |
| `manage.py` | Django CLI interface |

### Database
| File | Purpose |
|------|---------|
| `db.sqlite3` | SQLite database (created after migrate) |
| `*/migrations/` | Database migration files (DDL history) |
| `*/models.py` | ORM model definitions |

### Backend Logic
| File | Purpose |
|------|---------|
| `*/views.py` | Class-based views handling requests |
| `*/forms.py` | Django forms with validation |
| `*/admin.py` | Admin interface configuration |
| `*/urls.py` | App-specific URL routing |

### Frontend
| File | Purpose |
|------|---------|
| `templates/base.html` | Master template with styling |
| `templates/*/*.html` | App-specific templates |
| `static/` | CSS, JS, images (collectstatic) |

## 🔍 Important Files to Review

### To Understand the Project
1. **Start:** `README.md` - Overview
2. **Quick Setup:** `QUICKSTART.md` - Get running in 5 min
3. **Deep Dive:** `ARCHITECTURE.md` - System design

### To Run the Project
1. `manage.py` - All Django commands
2. `E_COMMERCE/settings.py` - Configuration
3. `products/management/commands/populate_db.py` - Load sample data

### To Understand Models
1. `users/models.py` - User system
2. `products/models.py` - Product catalog
3. `cart/models.py` - Shopping cart
4. `orders/models.py` - Order tracking

### To Understand Views
1. `E_COMMERCE/views.py` - Main views (home, dashboard)
2. `products/views.py` - Product browsing
3. `cart/views.py` - Shopping & checkout
4. `orders/views.py` - Order management

### To Understand Templates
1. `templates/base.html` - Styling (CSS variables, navbar, sidebar)
2. `templates/home.html` - Homepage layout
3. `templates/products/product_list.html` - Product grid
4. `templates/cart/checkout.html` - Checkout process

## 🎨 Template Structure

```
base.html (Master)
├── base.css styles
├── navbar (responsive)
├── sidebar (admin only)
├── messages (alerts)
├── {% block content %} - Page specific
└── footer

Each child template:
{% extends 'base.html' %}
{% block title %}...{% endblock %}
{% block content %}...{% endblock %}
```

## 🗄️ Database Schema Overview

```
User (Django built-in)
  ├── id, username, email, password, etc.
  └── Related:
      ├── UserProfile (1-to-1)
      ├── Cart (1-to-1)
      ├── Order (1-to-Many)
      └── Review (1-to-Many)

Product
  ├── id, name, slug, description, price, stock
  ├── images (4 image fields)
  ├── category (FK → Category)
  └── Related:
      ├── CartItem (1-to-Many)
      ├── OrderItem (1-to-Many)
      └── Review (1-to-Many)

Category
  ├── id, name, slug, description, icon

Order
  ├── id, order_number, user_id, total_price, status
  ├── shipping_address, shipping_city, etc.
  └── Related:
      ├── OrderItem (1-to-Many)
      └── Payment (1-to-1)

Cart
  ├── id, user_id
  └── Related:
      └── CartItem (1-to-Many)

Payment
  ├── id, order_id, transaction_id, amount, status

Review
  ├── id, product_id, user_id, rating, comment
```

## 🚀 Command Reference

```bash
# Setup
python manage.py migrate              # Create database
python manage.py createsuperuser      # Create admin account
python manage.py populate_db           # Load sample data

# Running
python manage.py runserver            # Start dev server

# Management
python manage.py shell                # Python shell with Django
python manage.py inspect_model        # View model fields
python manage.py dbshell              # Database shell

# Deployment
python manage.py collectstatic        # Collect static files
python manage.py makemigrations       # Create migrations
python manage.py check                # Check configuration
```

## 📊 App Relationships

```
users    → UserProfile (auth & profile)
products → Product (catalog)
         → Category (organization)
cart     → Cart, CartItem (shopping)
orders   → Order, OrderItem (tracking)
payments → Payment (transaction)
reviews  → Review (feedback)

Main relationships:
User → Cart → Order
Product → CartItem → Cart
Product → OrderItem → Order
Product → Review → User
```

## ✨ What Each App Does

| App | Purpose | Key Model |
|-----|---------|-----------|
| **users** | Authentication & profiles | UserProfile |
| **products** | Product catalog | Product |
| **categories** | Organize products | Category |
| **cart** | Shopping cart | Cart, CartItem |
| **orders** | Order management | Order, OrderItem |
| **payments** | Payment tracking | Payment |
| **reviews** | Product feedback | Review |

---

**This structure follows Django best practices with modular, reusable apps that can be used in other projects.**
