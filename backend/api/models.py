from django.db import models
from django.contrib.auth.models import User

class Transaction(models.Model):
    STATUS_CHOICES = [
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('pending', 'Pending'),
    ]
    
    # Explicitly set table name to match PostgreSQL
    class Meta:
        db_table = 'api_transaction'
        ordering = ['-date']
    
    # Fields matching your PostgreSQL table
    transaction_id = models.CharField(max_length=100, unique=True, db_column='transaction_id')
    date = models.DateTimeField(auto_now_add=True, db_column='date')
    customer = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        db_column='customer_id'
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2, db_column='amount')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, db_column='status')
    payment_method = models.CharField(max_length=50, blank=True, null=True, db_column='payment_method')
    currency = models.CharField(max_length=3, default='USD', db_column='currency')
    description = models.TextField(blank=True, null=True, db_column='description')
    created_at = models.DateTimeField(auto_now_add=True, db_column='created_at')
    updated_at = models.DateTimeField(auto_now=True, db_column='updated_at')
    
    def __str__(self):
        return f"{self.transaction_id} - {self.customer.username} - ${self.amount} - {self.status}"