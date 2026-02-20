from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.schemes.views import SchemeViewSet

router = DefaultRouter()
router.register(r'registry', SchemeViewSet, basename='scheme')

urlpatterns = [
    path('', include(router.urls)),
]
