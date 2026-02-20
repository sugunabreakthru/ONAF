from rest_framework import serializers
from apps.products.models import Product
from apps.users.serializers import UserSerializer

class ProductSerializer(serializers.ModelSerializer):
    farmer = UserSerializer(read_only=True)

    class Meta:
        model = Product
        fields = '__all__'
