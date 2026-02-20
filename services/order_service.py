from django.db import transaction
from apps.orders.models import Order, OrderItem
from apps.products.models import Product

@transaction.atomic
def create_order_with_items(user, items_data):
    total_amount = 0
    order = Order.objects.create(buyer=user, total_amount=0)

    for item in items_data:
        product = Product.objects.select_for_update().get(id=item['product_id'])
        quantity = item['quantity']

        if product.stock_available < quantity:
            raise ValueError(f"Not enough stock for {product.title}")

        # Deduct stock
        product.stock_available -= quantity
        product.save()

        price_at_purchase = product.price_per_unit
        total_amount += (price_at_purchase * quantity)

        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
            price_at_purchase=price_at_purchase
        )

    order.total_amount = total_amount
    order.save()
    
    return order
