from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from apps.schemes.models import Scheme
from apps.schemes.serializers import SchemeSerializer, EligibilityCheckSerializer

class SchemeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Scheme.objects.all()
    serializer_class = SchemeSerializer

    @action(detail=False, methods=['post'], url_path='check-eligibility')
    def check_eligibility(self, request):
        serializer = EligibilityCheckSerializer(data=request.data)
        if serializer.is_valid():
            crop = serializer.validated_data.get('crop')
            land_size = serializer.validated_data.get('land_size')
            
            # Mock eligibility logic: Returns schemes matching conditions
            eligible_schemes = self.queryset.filter(
                required_crop__icontains=crop, 
                required_land_size_min__lte=land_size
            )
            return Response(SchemeSerializer(eligible_schemes, many=True).data)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
