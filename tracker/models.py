from django.db import models

class Package(models.Model):
    tracking_id = models.CharField(max_length=50, unique=True)
    current_status = models.CharField(max_length=100)  # e.g., "In Transit"
    destination = models.CharField(max_length=255)     # e.g., "New York, NY"
    predicted_reason = models.CharField(max_length=255) # e.g., "Traffic Congestion"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tracking_id} - {self.current_status}"