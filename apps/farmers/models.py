import uuid
from django.db import models
from apps.users.models import User

class FarmerProfile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='farmer_profile')
    farm_size_acres = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    gps_location = models.CharField(max_length=255, null=True, blank=True)
    kyc_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Farmer Profile: {self.user.phone}"
