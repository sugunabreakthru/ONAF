from rest_framework import viewsets, status, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from apps.payments.models import Payment
from apps.payments.serializers import PaymentSerializer, RazorpayVerificationSerializer
from services.payment_service import verify_razorpay_payment

class PaymentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(order__buyer=self.request.user)

    @action(detail=False, methods=['post'], url_path='verify')
    def verify(self, request):
        serializer = RazorpayVerificationSerializer(data=request.data)
        if serializer.is_valid():
            success, message = verify_razorpay_payment(
                serializer.validated_data['order_id'],
                serializer.validated_data['razorpay_payment_id'],
                serializer.validated_data['razorpay_signature']
            )
            if success:
                return Response({"detail": "Payment successful"}, status=status.HTTP_200_OK)
            return Response({"detail": message}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
