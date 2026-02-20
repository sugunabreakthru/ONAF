import uuid
from django.db import models

class Scheme(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField()
    amount_up_to = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    apply_url = models.URLField(max_length=500, null=True, blank=True)
    required_land_size_min = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    required_crop = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.name
