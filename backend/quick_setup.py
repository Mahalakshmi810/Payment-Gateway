# quick_setup.py
import os
import subprocess

print("=== Django Quick Setup ===")

# 1. Check if Django project exists
if not os.path.exists("manage.py"):
    print("Creating Django project...")
    subprocess.run(["django-admin", "startproject", "shopeasy", "."])
    print("✓ Django project created")
else:
    print("✓ Django project already exists")

# 2. Check if api app exists
if not os.path.exists("api"):
    print("Creating api app...")
    subprocess.run(["python", "manage.py", "startapp", "api"])
    print("✓ Api app created")
else:
    print("✓ Api app already exists")

# 3. Create models.py
models_code = '''from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    is_superadmin = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image_url = models.URLField(max_length=500)
    stock = models.IntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)

class Transaction(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=[('success','Success'),('failed','Failed')])
    created_at = models.DateTimeField(auto_now_add=True)
'''

with open("api/models.py", "w") as f:
    f.write(models_code)
print("✓ Created api/models.py")

# 4. Update settings.py
settings_path = "shopeasy/settings.py"
if os.path.exists(settings_path):
    with open(settings_path, "r") as f:
        content = f.read()
    
    # Add api to INSTALLED_APPS
    if "'api'" not in content:
        content = content.replace(
            "INSTALLED_APPS = [",
            "INSTALLED_APPS = [\n    'api',"
        )
    
    # Add PostgreSQL database config
    if "DATABASES" in content:
        # Replace SQLite with PostgreSQL
        postgres_config = '''
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'shopeasy_db',
        'USER': 'postgres',
        'PASSWORD': 'postgres',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
'''
        # Find and replace DATABASES section
        lines = content.split('\n')
        new_lines = []
        skip = False
        for line in lines:
            if 'DATABASES = {' in line:
                new_lines.append(postgres_config.strip())
                skip = True
            elif skip and line.strip() == '}':
                skip = False
            elif not skip:
                new_lines.append(line)
        
        content = '\n'.join(new_lines)
    
    with open(settings_path, "w") as f:
        f.write(content)
    print("✓ Updated settings.py")

print("\n✅ Setup complete! Now run these commands:")
print("1. python manage.py makemigrations")
print("2. python manage.py migrate")
print("3. python manage.py createsuperuser")
print("4. python sample_data.py")