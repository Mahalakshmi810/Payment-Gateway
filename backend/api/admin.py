from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['transaction_id', 'customer', 'amount', 'status', 'date', 'payment_method']
    list_filter = ['status', 'payment_method', 'date']
    search_fields = ['transaction_id', 'customer__username', 'customer__email']
    readonly_fields = ['transaction_id', 'date', 'created_at', 'updated_at']
    date_hierarchy = 'date'
    
    fieldsets = (
        ('Transaction Information', {
            'fields': ('transaction_id', 'customer', 'amount', 'currency', 'status')
        }),
        ('Payment Details', {
            'fields': ('payment_method', 'description')
        }),
        ('Timestamps', {
            'fields': ('date', 'created_at', 'updated_at')
        }),
    )