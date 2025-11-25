from django.db import models
from django.utils import timezone

class RFIDProduct(models.Model):
    product_id = models.CharField(
        max_length=1000,
        unique=True,
        help_text="Unique ID encoded on the RFID tag"
    )
    product_name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)

    manufacture_date = models.DateField()
    expiry_date = models.DateField()

    discontinued = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product_name} ({self.product_id})"

    @property
    def is_expired(self):
        return timezone.now().date() > self.expiry_date

    @property
    def is_valid_for_scan(self):
        return not self.is_expired and not self.discontinued
