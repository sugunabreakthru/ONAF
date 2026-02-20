from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.farmers.views import FarmerProfileViewSet

router = DefaultRouter()
router.register(r'profiles', FarmerProfileViewSet, basename='farmer-profile')

urlpatterns = [
    path('', include(router.urls)),
]
