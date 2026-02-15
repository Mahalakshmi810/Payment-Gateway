from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Transaction

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class TransactionSerializer(serializers.ModelSerializer):
    # Nested serializer to show customer details in response
    customer_details = UserSerializer(source='customer', read_only=True)
    # For writing, we accept customer_id
    customer = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        write_only=True
    )
    
    class Meta:
        model = Transaction
        fields = [
            'id',
            'transaction_id',
            'date',
            'customer',
            'customer_details',
            'amount',
            'status',
            'payment_method',
            'currency',
            'description',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'date', 'created_at', 'updated_at']

class TransactionCreateSerializer(serializers.Serializer):
    """For creating new transactions from frontend"""
    transaction_id = serializers.CharField(max_length=100)
    amount = serializers.DecimalField(max_digits=10, decimal_places=2)
    status = serializers.ChoiceField(choices=['success', 'failed', 'pending'])
    payment_method = serializers.CharField(required=False, allow_blank=True)
    currency = serializers.CharField(default='USD', required=False)
    description = serializers.CharField(required=False, allow_blank=True)
    
    def validate_transaction_id(self, value):
        if Transaction.objects.filter(transaction_id=value).exists():
            raise serializers.ValidationError("Transaction ID already exists")
        return value

# ========== AUTH SERIALIZERS ==========

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'first_name', 'last_name']

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"password": "Passwords don't match"})
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
    
    def validate(self, data):
        from django.contrib.auth import authenticate
        user = authenticate(username=data['username'], password=data['password'])
        if user and user.is_active:
            return {'user': user}
        raise serializers.ValidationError("Invalid credentials")