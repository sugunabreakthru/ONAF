import uuid
from django.db import models
from apps.users.models import User

class Product(models.Model):
    UNIT_CHOICES = (
        ('KG', 'Kilogram'),
        ('TON', 'Ton'),
        ('LITER', 'Liter'),
        ('PIECE', 'Piece')
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    farmer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products')
    title = models.CharField(max_length=255)
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=15, choices=UNIT_CHOICES, default='KG')
    stock_available = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.farmer.phone}"
