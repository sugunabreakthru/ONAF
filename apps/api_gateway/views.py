from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from apps.users.models import User
from apps.products.models import Product
from apps.orders.models import Order
from apps.schemes.models import Scheme
from services.order_service import create_order_with_items


# ---- HOMEPAGE ----
def home(request):
    return render(request, 'web/home.html')


# ---- AUTH ----
def register_view(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        role = request.POST.get('role', 'BUYER')
        if User.objects.filter(phone=phone).exists():
            return render(request, 'web/register.html', {'error': 'Phone number already registered.'})
        user = User.objects.create_user(phone=phone, password=password, role=role)
        login(request, user)
        messages.success(request, f'Welcome to AgriONDC, {phone}! 🎉')
        return redirect('dashboard')
    return render(request, 'web/register.html')


def login_view(request):
    if request.method == 'POST':
        phone = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=phone, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        return render(request, 'web/login.html', {'form': {'errors': True}})
    return render(request, 'web/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


# ---- DASHBOARD ----
@login_required
def dashboard(request):
    context = {
        'total_orders': Order.objects.filter(buyer=request.user).count(),
        'total_products': Product.objects.filter(farmer=request.user).count() if request.user.role == 'FARMER' else 0,
        'recent_orders': Order.objects.filter(buyer=request.user).order_by('-created_at')[:5],
    }
    return render(request, 'web/dashboard.html', context)


# ---- PRODUCT CATALOG ----
def product_catalog(request):
    search = request.GET.get('search', '')
    products = Product.objects.filter(stock_available__gt=0)
    if search:
        products = products.filter(title__icontains=search)
    return render(request, 'web/catalog.html', {'products': products})


# ---- FARMER PRODUCT MANAGEMENT ----
@login_required
def farmer_products(request):
    products = Product.objects.filter(farmer=request.user)
    return render(request, 'web/farmer_products.html', {'products': products})


@login_required
def add_product(request):
    if request.method == 'POST':
        try:
            Product.objects.create(
                farmer=request.user,
                title=request.POST.get('title'),
                price_per_unit=request.POST.get('price_per_unit'),
                unit=request.POST.get('unit', 'KG'),
                stock_available=request.POST.get('stock_available'),
            )
            messages.success(request, 'Product listed on the marketplace! ✅')
            return redirect('farmer_products')
        except Exception as e:
            return render(request, 'web/add_product.html', {'error': str(e)})
    return render(request, 'web/add_product.html')


@login_required
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, farmer=request.user)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Listing removed.')
    return redirect('farmer_products')


# ---- ORDER MANAGEMENT ----
@login_required
def place_order(request):
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        quantity = float(request.POST.get('quantity', 1))
        try:
            order = create_order_with_items(request.user, [{'product_id': product_id, 'quantity': quantity}])
            messages.success(request, f'Order placed successfully! 🛒 Order ID: {str(order.id)[:8]}')
        except Exception as e:
            messages.error(request, f'Order failed: {str(e)}')
    return redirect('product_catalog')


@login_required
def my_orders(request):
    orders = Order.objects.filter(buyer=request.user).prefetch_related('items').order_by('-created_at')
    return render(request, 'web/orders.html', {'orders': orders})


# ---- GOVERNMENT SCHEMES ----
def schemes_list(request):
    schemes = Scheme.objects.all()
    return render(request, 'web/schemes.html', {'schemes': schemes, 'eligible_schemes': None})


def schemes_check(request):
    if request.method == 'POST':
        crop = request.POST.get('crop', '')
        land_size = request.POST.get('land_size', 0)
        all_schemes = Scheme.objects.all()
        eligible = all_schemes.filter(
            required_crop__icontains=crop,
            required_land_size_min__lte=float(land_size)
        )
        return render(request, 'web/schemes.html', {
            'schemes': all_schemes,
            'eligible_schemes': eligible,
        })
    return redirect('schemes_list')
