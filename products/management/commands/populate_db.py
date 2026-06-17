from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from categories.models import Category
from products.models import Product
from django.core.files.base import ContentFile
from PIL import Image
from io import BytesIO

class Command(BaseCommand):
    help = 'Populate database with sample data'
    
    def create_sample_image(self):
        """Create a sample image for products"""
        img = Image.new('RGB', (400, 400), color='#2563eb')
        img_bytes = BytesIO()
        img.save(img_bytes, format='JPEG')
        img_bytes.seek(0)
        return ContentFile(img_bytes.read(), name='sample.jpg')
    
    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create categories
        categories_data = [
            {'name': 'Electronics', 'slug': 'electronics', 'description': 'Latest electronic devices and gadgets', 'icon': 'bi-lightning'},
            {'name': 'Clothing', 'slug': 'clothing', 'description': 'Fashion and apparel', 'icon': 'bi-bag'},
            {'name': 'Books', 'slug': 'books', 'description': 'Books and educational materials', 'icon': 'bi-book'},
            {'name': 'Home & Kitchen', 'slug': 'home-kitchen', 'description': 'Home and kitchen products', 'icon': 'bi-house'},
            {'name': 'Sports', 'slug': 'sports', 'description': 'Sports and outdoor equipment', 'icon': 'bi-basketball'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'slug': cat_data['slug'], 'description': cat_data['description'], 'icon': cat_data['icon']}
            )
            categories[cat_data['name']] = cat
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created category: {cat.name}'))
        
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser('admin', 'admin@example.com', 'admin123456')
            self.stdout.write(self.style.SUCCESS('✓ Created admin user (admin / admin123456)'))
        
        # Create sample products
        products_data = [
            {
                'name': 'Wireless Headphones',
                'category': 'Electronics',
                'description': 'High-quality wireless headphones with noise cancellation and 30-hour battery life.',
                'short_description': 'Premium wireless headphones',
                'price': 199.99,
                'discount_price': 149.99,
                'stock': 50,
                'is_featured': True,
            },
            {
                'name': 'Smartphone X Pro',
                'category': 'Electronics',
                'description': 'Latest flagship smartphone with advanced camera system and 5G connectivity.',
                'short_description': 'Latest flagship phone',
                'price': 999.99,
                'discount_price': 799.99,
                'stock': 30,
                'is_featured': True,
            },
            {
                'name': 'Laptop Pro 15',
                'category': 'Electronics',
                'description': 'Powerful laptop for professionals with Intel i9 and RTX 3090 graphics.',
                'short_description': 'Professional laptop',
                'price': 2499.99,
                'discount_price': None,
                'stock': 20,
                'is_featured': True,
            },
            {
                'name': 'Casual T-Shirt',
                'category': 'Clothing',
                'description': 'Comfortable and stylish casual t-shirt made from premium cotton.',
                'short_description': 'Casual comfort wear',
                'price': 29.99,
                'discount_price': 19.99,
                'stock': 100,
                'is_featured': False,
            },
            {
                'name': 'Jeans Blue',
                'category': 'Clothing',
                'description': 'Classic blue jeans perfect for any occasion.',
                'short_description': 'Classic blue jeans',
                'price': 79.99,
                'discount_price': 59.99,
                'stock': 80,
                'is_featured': False,
            },
            {
                'name': 'Python Programming',
                'category': 'Books',
                'description': 'Complete guide to Python programming for beginners and advanced users.',
                'short_description': 'Python guide book',
                'price': 49.99,
                'discount_price': None,
                'stock': 150,
                'is_featured': False,
            },
            {
                'name': 'Stainless Steel Cookware Set',
                'category': 'Home & Kitchen',
                'description': 'Complete cookware set with 10 pieces for all your cooking needs.',
                'short_description': 'Cookware set',
                'price': 199.99,
                'discount_price': 149.99,
                'stock': 40,
                'is_featured': True,
            },
            {
                'name': 'Running Shoes',
                'category': 'Sports',
                'description': 'Professional running shoes with advanced cushioning and support.',
                'short_description': 'Professional running shoes',
                'price': 129.99,
                'discount_price': 99.99,
                'stock': 60,
                'is_featured': False,
            },
        ]
        
        for prod_data in products_data:
            category = categories[prod_data['category']]
            slug = prod_data['name'].lower().replace(' ', '-')
            
            if not Product.objects.filter(slug=slug).exists():
                product = Product.objects.create(
                    name=prod_data['name'],
                    slug=slug,
                    category=category,
                    description=prod_data['description'],
                    short_description=prod_data['short_description'],
                    price=prod_data['price'],
                    discount_price=prod_data['discount_price'],
                    stock=prod_data['stock'],
                    is_featured=prod_data['is_featured'],
                    image=self.create_sample_image(),
                )
                self.stdout.write(self.style.SUCCESS(f'✓ Created product: {product.name}'))
        
        self.stdout.write(self.style.SUCCESS('\n✓ Sample data created successfully!'))
        self.stdout.write('Admin credentials: username=admin, password=admin123456')
