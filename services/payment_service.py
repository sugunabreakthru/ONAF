import razorpay
from django.conf import settings
from apps.orders.models import Order
from apps.payments.models import Payment

# Fallback for hackathon running (normally stored in env variables)
RAZORPAY_KEY_ID = getattr(settings, 'RAZORPAY_KEY_ID', 'test_key_id')
RAZORPAY_KEY_SECRET = getattr(settings, 'RAZORPAY_KEY_SECRET', 'test_secret')

client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))

def create_razorpay_order(order_id):
    order = Order.objects.get(id=order_id)
    
    rp_order = client.order.create({
        "amount": int(order.total_amount * 100), # Amount in paise
        "currency": "INR",
        "receipt": str(order.id)
    })
    
    payment = Payment.objects.create(
        order=order,
        razorpay_order_id=rp_order['id'],
        status='CREATED'
    )
    
    return rp_order['id']

def verify_razorpay_payment(order_id, payment_id, signature):
    try:
        payment = Payment.objects.get(order__id=order_id)
        
        # Verify the signature
        client.utility.verify_payment_signature({
            'razorpay_order_id': payment.razorpay_order_id,
            'razorpay_payment_id': payment_id,
            'razorpay_signature': signature
        })
        
        payment.razorpay_payment_id = payment_id
        payment.razorpay_signature = signature
        payment.status = 'SUCCESS'
        payment.save()
        
        payment.order.status = 'CONFIRMED'
        payment.order.save()
        
        return True, "Payment verified successfully"
    except razorpay.errors.SignatureVerificationError:
        return False, "Invalid signature"
    except Exception as e:
        return False, str(e)
