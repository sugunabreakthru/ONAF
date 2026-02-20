from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from apps.api_gateway import views as web_views
import config.admin_register  # noqa: F401 — registers all models with admin

urlpatterns = [
    path('admin/', admin.site.urls),

    # ---- OpenAPI Docs ----
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

    # ---- REST API Routes ----
    path('api/v1/auth/', include('apps.users.urls')),
    path('api/v1/farmers/', include('apps.farmers.urls')),
    path('api/v1/products/', include('apps.products.urls')),
    path('api/v1/orders/', include('apps.orders.urls')),
    path('api/v1/payments/', include('apps.payments.urls')),
    path('api/v1/schemes/', include('apps.schemes.urls')),

    # ---- Web UI Routes ----
    path('', web_views.home, name='home'),
    path('auth/', include('apps.api_gateway.urls')),
    path('dashboard/', web_views.dashboard, name='dashboard'),
    # Products
    path('products/', web_views.product_catalog, name='product_catalog'),
    path('products/mine/', web_views.farmer_products, name='farmer_products'),
    path('products/add/', web_views.add_product, name='add_product'),
    path('products/<uuid:product_id>/delete/', web_views.delete_product, name='delete_product'),
    # Orders
    path('orders/', web_views.my_orders, name='my_orders'),
    path('orders/place/', web_views.place_order, name='place_order'),
    # Schemes
    path('schemes/', web_views.schemes_list, name='schemes_list'),
    path('schemes/check/', web_views.schemes_check, name='schemes_check'),
]
