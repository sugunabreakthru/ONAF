from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from apps.orders.models import Order, OrderItem
from apps.products.models import Product
from apps.orders.serializers import OrderSerializer
from services.order_service import create_order_with_items

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(buyer=self.request.user)

    def create(self, request, *args, **kwargs):
        items_data = request.data.get('items', [])
        if not items_data:
            return Response({"detail": "No items provided"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            order = create_order_with_items(request.user, items_data)
            return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
