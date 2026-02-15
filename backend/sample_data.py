# sample_data.py - Place this in BACKEND folder
import os
import django
import sys

# Add current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shopeasy.settings')
django.setup()

# Now import models
from api.models import User, Product, Order, Transaction

print("=" * 50)
print("CREATING SAMPLE DATA FOR SHOPEASY")
print("=" * 50)

# 1. Create regular user
print("\n1. Creating demo user...")
try:
    user = User.objects.create_user(
        email='user@demo.com',
        username='demouser',
        password='user123',
        first_name='Demo',
        last_name='User'
    )
    print(f"   ✓ Created user: {user.email}")
except Exception as e:
    print(f"   ⚠ User already exists or error: {e}")
    # Try to get existing user
    user = User.objects.filter(email='user@demo.com').first()

# 2. Create admin user (if not exists)
print("\n2. Creating admin user...")
try:
    admin = User.objects.create_superuser(
        email='admin@shopeasy.com',
        username='admin',
        password='admin123'
    )
    admin.is_superadmin = True
    admin.save()
    print(f"   ✓ Created admin: {admin.email}")
except Exception as e:
    print(f"   ⚠ Admin already exists or error: {e}")

# 3. Create products
print("\n3. Creating sample products...")
products_data = [
    {
        'name': 'Wireless Headphones',
        'description': 'Premium noise-cancelling wireless headphones with 30hr battery life.',
        'price': 129.99,
        'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e',
        'stock': 50
    },
    {
        'name': 'Smart Watch',
        'description': 'Fitness tracker with heart rate monitor and GPS.',
        'price': 199.99,
        'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30',
        'stock': 30
    },
    {
        'name': 'Laptop Backpack',
        'description': 'Water-resistant backpack with laptop compartment and USB port.',
        'price': 49.99,
        'image_url': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62',
        'stock': 100
    },
    {
        'name': 'Bluetooth Speaker',
        'description': 'Portable Bluetooth speaker with 360° sound and 12hr battery.',
        'price': 79.99,
        'image_url': 'https://images.unsplash.com/photo-1546435770-a3e426bf472b',
        'stock': 40
    },
    {
        'name': 'Smartphone',
        'description': 'Latest model with 128GB storage and dual camera.',
        'price': 999.99,
        'image_url': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9',
        'stock': 20
    },
    {
        'name': 'Coffee Maker',
        'description': 'Programmable coffee maker with thermal carafe.',
        'price': 89.99,
        'image_url': 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085',
        'stock': 25
    }
]

for data in products_data:
    try:
        product = Product.objects.create(**data)
        print(f"   ✓ {product.name}: ${product.price}")
    except Exception as e:
        print(f"   ⚠ Product '{data['name']}' error: {e}")

print("\n" + "=" * 50)
print("✅ SAMPLE DATA CREATED SUCCESSFULLY!")
print("=" * 50)
print("\n📋 LOGIN CREDENTIALS:")
print("-" * 30)
print("👤 REGULAR USER:")
print("   Email: user@demo.com")
print("   Password: user123")
print("\n👑 SUPER ADMIN:")
print("   Email: admin@shopeasy.com")
print("   Password: admin123")
print("\n🌐 API ENDPOINTS:")
print("-" * 30)
print("   Products: http://localhost:8000/api/products/")
print("   Admin Dashboard: http://localhost:8000/api/admin/dashboard/")
print("\n🚀 Start server: python manage.py runserver")
print("=" * 50)