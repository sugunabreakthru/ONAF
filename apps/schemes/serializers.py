from rest_framework import serializers
from apps.schemes.models import Scheme

class SchemeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Scheme
        fields = '__all__'

class EligibilityCheckSerializer(serializers.Serializer):
    crop = serializers.CharField(max_length=100)
    land_size = serializers.DecimalField(max_digits=5, decimal_places=2)
