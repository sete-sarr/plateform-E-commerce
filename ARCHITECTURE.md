# Architecture & Design Documentation

## 🏗️ System Architecture

### Overview
EZShop follows a modular Django architecture with clear separation of concerns:

```
┌─────────────────────────────────────────┐
│         Frontend (Templates)            │
│  - HTML5 + Bootstrap 5                  │
│  - Responsive Design                    │
│  - Chart.js for Analytics               │
└────────────────────┬────────────────────┘
                     │
┌────────────────────▼────────────────────┐
│      URLs & Routing (urls.py)           │
│  - Main urls in E_COMMERCE/             │
│  - App-specific urls                    │
└────────────────────┬────────────────────┘
                     │
┌────────────────────▼────────────────────┐
│       Views (Class-Based Views)         │
│  - ProductListView                      │
│  - OrderDetailView                      │
│  - CheckoutView                         │
│  - DashboardView                        │
└────────────────────┬────────────────────┘
                     │
┌────────────────────▼────────────────────┐
│       Forms & Validation                │
│  - ProductForm                          │
│  - CheckoutForm                         │
│  - ReviewForm                           │
└────────────────────┬────────────────────┘
                     │
┌────────────────────▼────────────────────┐
│         Data Models (models.py)         │
│  - User/Product/Order/Payment           │
│  - Relationships & Constraints          │
└────────────────────┬────────────────────┘
                     │
┌────────────────────▼────────────────────┐
│      Database (SQLite/PostgreSQL)       │
│  - Tables created via migrations        │
│  - Indexes for performance              │
└─────────────────────────────────────────┘
```

## 📦 App Structure

### 1. **users** - Authentication & User Management
**Purpose:** Handle user registration, authentication, and profile management

**Key Components:**
- `UserProfile` model - Extended user info (role, address, phone)
- `RegisterView` - User registration with validation
- `LoginView` - Authentication
- `UserProfileView` - View profile
- Signal handlers - Auto-create profile on user creation

**Database:**
- User (Django built-in) -> UserProfile (one-to-one)

---

### 2. **products** - Product Management
**Purpose:** Manage product catalog and inventory

**Key Components:**
- `Product` model - Product details (name, price, stock, images)
- `ProductListView` - Browse products with filters
- `ProductDetailView` - View product with reviews
- Product CRUD operations for admins
- Search & filtering functionality

**Features:**
- Multiple product images
- Discount pricing
- Stock management
- Featured products
- Product ratings

---

### 3. **categories** - Category Management
**Purpose:** Organize products into categories

**Key Components:**
- `Category` model - Category with icon and slug
- `CategoryListView` - Browse all categories
- `CategoryProductsView` - View products in category

---

### 4. **cart** - Shopping Cart
**Purpose:** Manage shopping cart and checkout

**Key Components:**
- `Cart` model - One cart per user
- `CartItem` model - Individual items in cart
- `CartView` - View cart
- `AddToCartView` - Add product
- `CheckoutView` - Process checkout
- Order creation and payment tracking

**Process:**
```
Add to Cart → View Cart → Update Quantities → Checkout → Place Order
```

---

### 5. **orders** - Order Management
**Purpose:** Manage customer orders and tracking

**Key Components:**
- `Order` model - Order with shipping info
- `OrderItem` model - Products in order
- `OrderListView` - View user's orders
- `OrderDetailView` - Order details
- `AllOrdersView` - Admin view of all orders
- Order status updates (pending → delivered)

**Order Status Flow:**
```
Pending → Processing → Shipped → Delivered ✓
   ↓
 Cancelled ✗
```

---

### 6. **payments** - Payment Tracking
**Purpose:** Track and manage payments

**Key Components:**
- `Payment` model - Payment information
- Payment status tracking
- Transaction ID generation
- Multiple payment methods support

**Payment Methods:**
- Credit/Debit Card
- PayPal
- Bank Transfer
- Cash on Delivery

---

### 7. **reviews** - Product Reviews
**Purpose:** Allow customers to leave product reviews

**Key Components:**
- `Review` model - Rating and comment
- `AddReviewView` - Create/update review
- Star rating system
- Verified purchase badge
- Review listing on product detail

---

## 🔄 Data Flow

### Shopping Flow
```
1. User Registration
   Register → Create User → Create UserProfile → Create Cart
   
2. Product Browse
   Category/Search → Filter Args → ProductListView → Render Products
   
3. Product Details
   Product.slug → ProductDetailView → Get Reviews → Render Detail
   
4. Add to Cart
   POST /cart/add/ → Create/Update CartItem → Redirect
   
5. Checkout
   CartView → CheckoutView → Order Creation → Payment Record → Clear Cart
   
6. Order Tracking
   User Dashboard → OrderListView → Order History → Order Details
```

### Admin Flow
```
1. Admin Login
   /admin/ → Authentication → Admin Panel
   
2. Product Management
   Create/Edit/Delete Products → Admin Interface
   
3. Order Management
   View Orders → Update Status → Notifications
   
4. Dashboard
   View Analytics → Sales Chart → Statistics
```

## 🛡️ Security Implementation

### Authentication
- Django's built-in authentication system
- Password hashing with PBKDF2
- Session-based authentication
- Login required mixins (`LoginRequiredMixin`)

### Authorization
- User permissions via `UserPassesTestMixin`
- Admin-only views
- Role-based access (admin vs customer)
- Permission decorators

### Form Security
- CSRF tokens on all forms
- Form validation and sanitization
- Input type restrictions (email, number, etc.)
- SQL injection protection via ORM

### Data Protection
- Template auto-escaping (XSS prevention)
- Secure password validation
- Email verification ready
- Rate limiting ready

## 📊 Database Design

### Entity Relationships
```
User (Django)
├── UserProfile (OneToOne)
├── Cart (OneToOne)
│   └── CartItem (ForeignKey)
│       └── Product (ForeignKey)
├── Order (ForeignKey)
│   ├── OrderItem (ForeignKey)
│   │   └── Product (ForeignKey)
│   └── Payment (OneToOne)
└── Review (ForeignKey)
    └── Product (ForeignKey)

Product
├── Category (ForeignKey)
├── CartItem (ForeignKey)
├── OrderItem (ForeignKey)
└── Review (ForeignKey)
```

### Indexes for Performance
- Product.slug (unique)
- Order.order_number (unique)
- Order.user (foreign key)
- Order.status (filter)
- Category.slug (unique)

## 🎨 Template Hierarchy

```
base.html (Master template)
├── navbar (Navigation & User menu)
├── sidebar (Admin navigation)
├── messages (Alert system)
└── footer (Footer)

home.html (extends base)
├── Hero section
├── Stats cards
├── Featured products
├── Categories
└── Latest products

products/product_list.html
├── Filter form
├── Product grid
└── Pagination

products/product_detail.html
├── Product images
├── Product info
├── Reviews section
└── Related products

cart/cart.html
├── Cart items table
└── Order summary

cart/checkout.html
├── Checkout form
└── Order summary

orders/order_list.html
└── Orders table

orders/order_detail.html
├── Order items
├── Shipping address
└── Order summary

dashboard.html
├── Statistics cards
├── Status breakdown
├── Sales chart
└── Recent orders
```

## 🔧 View Patterns

### List Views (Pagination & Filtering)
```python
class ProductListView(ListView):
    model = Product
    paginate_by = 12
    
    def get_queryset(self):
        # Apply filters
        # Apply search
        return queryset
```

### Detail Views (Single Object)
```python
class ProductDetailView(DetailView):
    model = Product
    slug_field = 'slug'
    
    def get_context_data(self):
        # Add related data
        return context
```

### Form Views (Create/Update)
```python
class CheckoutView(LoginRequiredMixin, View):
    def get(self, request):
        # Display form
        
    def post(self, request):
        # Process form
        # Create order
```

## 🚀 Performance Considerations

### Database Optimization
- Use `select_related()` for ForeignKey
- Use `prefetch_related()` for ManyToMany
- Add appropriate indexes
- Query limiting with pagination

### Caching (Future)
- Cache products list
- Cache category list
- Cache featured products
- Use Redis for sessions

### Static Files
- Minify CSS/JS
- Use CDN for delivery
- Lazy load images
- Compress images

## 📈 Scalability

### Current Limitations
- SQLite (file-based) - OK for development
- Single server deployment
- No load balancing
- No caching layer

### Production Upgrades
- PostgreSQL for database
- Redis for caching
- Celery for async tasks
- Docker containerization
- CDN for static files
- S3/Cloud storage for media

## 🔄 Data Consistency

### Atomic Transactions
- Cart to Order creation
- Order item creation with order
- Payment creation with order

### Data Validity
- Stock validation before order
- Price snapshot in OrderItem
- User profile required for order
- Email validation on registration

---

**This architecture supports a scalable, maintainable e-commerce platform with clean separation of concerns and Django best practices.**
