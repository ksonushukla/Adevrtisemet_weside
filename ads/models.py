from django.conf import settings
from django.db import models

class Ad(models.Model):  # one class = one MySQL table
    CATEGORIES = [(c, c) for c in ["Electronics", "Vehicles", "Property", "Furniture", "Fashion", "Services", "Other"]]
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="ads")
    title = models.CharField(max_length=120)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    category = models.CharField(max_length=30, choices=CATEGORIES)
    image = models.ImageField(upload_to="ads/")
    location = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]  # newest first
