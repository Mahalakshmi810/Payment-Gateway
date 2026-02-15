from rest_framework import generics, permissions, status, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from django.contrib.auth import login, logout
from knox.models import AuthToken
from django.contrib.auth.models import User
from django.db import connection
from django.db.models import Sum, Count
from .models import Transaction
from .serializers import (
    UserSerializer, RegisterSerializer, LoginSerializer,
    TransactionSerializer, TransactionCreateSerializer
)
import uuid

# ========== TRANSACTION VIEWS ==========

class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filter transactions based on user role"""
        user = self.request.user
        if user.is_superuser:
            # Admin sees all transactions with customer details
            return Transaction.objects.all().select_related('customer').order_by('-date')
        else:
            # Regular users see only their own transactions
            return Transaction.objects.filter(customer=user).select_related('customer').order_by('-date')
    
    @action(detail=False, methods=['post'])
    def record(self, request):
        """Record a new transaction - called from frontend after payment"""
        serializer = TransactionCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Create transaction using Django ORM
        transaction = Transaction.objects.create(
            transaction_id=serializer.validated_data['transaction_id'],
            customer=request.user,
            amount=serializer.validated_data['amount'],
            status=serializer.validated_data['status'],
            payment_method=serializer.validated_data.get('payment_method', ''),
            currency=serializer.validated_data.get('currency', 'USD'),
            description=serializer.validated_data.get('description', '')
        )
        
        return Response(
            TransactionSerializer(transaction).data,
            status=status.HTTP_201_CREATED
        )
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Get transaction statistics for dashboard"""
        user = request.user
        
        if user.is_superuser:
            # Admin stats from the view we created
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM admin_dashboard_stats")
                row = cursor.fetchone()
                stats = {
                    'total_transactions': row[0],
                    'successful_transactions': row[1],
                    'failed_transactions': row[2],
                    'total_revenue': float(row[3]) if row[3] else 0,
                    'revenue_last_30_days': float(row[4]) if row[4] else 0
                }
        else:
            # User stats - aggregate their own transactions
            user_transactions = Transaction.objects.filter(customer=user)
            stats = {
                'total_transactions': user_transactions.count(),
                'successful_transactions': user_transactions.filter(status='success').count(),
                'failed_transactions': user_transactions.filter(status='failed').count(),
                'total_revenue': user_transactions.filter(status='success').aggregate(
                    total=Sum('amount')
                )['total'] or 0
            }
        
        # Get recent transactions
        recent = self.get_queryset()[:10]
        stats['recent_transactions'] = TransactionSerializer(recent, many=True).data
        
        return Response(stats)

# ========== ADMIN DASHBOARD VIEW ==========

class AdminDashboardView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated, permissions.IsAdminUser]
    
    def get(self, request):
        """Get complete admin dashboard data"""
        if not request.user.is_superuser:
            return Response(
                {'error': 'Admin access required'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Get stats from the PostgreSQL view
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM admin_dashboard_stats")
            row = cursor.fetchone()
            
            # Get all transactions with customer details for the table
            cursor.execute("""
                SELECT 
                    t.transaction_id,
                    t.date,
                    u.username as customer_name,
                    u.email as customer_email,
                    t.amount,
                    t.status,
                    t.payment_method,
                    t.currency
                FROM api_transaction t
                JOIN auth_user u ON t.customer_id = u.id
                ORDER BY t.date DESC
                LIMIT 100
            """)
            
            columns = [col[0] for col in cursor.description]
            transactions = []
            for row_data in cursor.fetchall():
                transaction = dict(zip(columns, row_data))
                # Format amount as float
                transaction['amount'] = float(transaction['amount'])
                transactions.append(transaction)
        
        data = {
            'stats': {
                'total_transactions': row[0],
                'successful_transactions': row[1],
                'failed_transactions': row[2],
                'total_revenue': float(row[3]) if row[3] else 0,
                'revenue_last_30_days': float(row[4]) if row[4] else 0
            },
            'transactions': transactions
        }
        
        return Response(data)

# ========== AUTHENTICATION VIEWS ==========

class RegisterView(generics.GenericAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token = AuthToken.objects.create(user)[1]
        
        return Response({
            'user': UserSerializer(user).data,
            'token': token
        }, status=status.HTTP_201_CREATED)

class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        login(request, user)
        token = AuthToken.objects.create(user)[1]
        
        return Response({
            'user': UserSerializer(user).data,
            'token': token
        })

class LogoutView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        request._auth.delete()
        logout(request)
        return Response({'message': 'Successfully logged out'})

class UserProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user