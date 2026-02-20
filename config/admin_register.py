from django.contrib import admin
from apps.users.models import User
from apps.farmers.models import FarmerProfile
from apps.products.models import Product
from apps.orders.models import Order, OrderItem
from apps.payments.models import Payment
from apps.schemes.models import Scheme

# ---- User ----
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('phone', 'role', 'is_active', 'is_staff', 'date_joined')
    list_filter = ('role', 'is_active', 'is_staff')
    search_fields = ('phone',)
    ordering = ('-date_joined',)

# ---- Farmer ----
@admin.register(FarmerProfile)
class FarmerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'farm_size_acres', 'kyc_verified', 'created_at')
    list_filter = ('kyc_verified',)

# ---- Products ----
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'farmer', 'price_per_unit', 'unit', 'stock_available', 'created_at')
    list_filter = ('unit',)
    search_fields = ('title', 'farmer__phone')

# ---- Orders ----
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'buyer', 'total_amount', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('buyer__phone',)
    inlines = [OrderItemInline]

# ---- Payments ----
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('order', 'razorpay_payment_id', 'status', 'created_at')
    list_filter = ('status',)

# ---- Schemes ----
@admin.register(Scheme)
class SchemeAdmin(admin.ModelAdmin):
    list_display = ('name', 'amount_up_to', 'required_crop', 'required_land_size_min')
    search_fields = ('name', 'required_crop')
