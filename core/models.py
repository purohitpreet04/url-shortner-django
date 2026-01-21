from django.db import models

class Tenant(models.Model):
    name = models.CharField(max_length=100)
    domain = models.CharField(max_length=255, unique=True, help_text="The domain name for this tenant (e.g., example.com, localhost:8000)")
    title = models.CharField(max_length=100, default="URL Shortener")
    primary_color = models.CharField(max_length=7, default="#007bff")
    secondary_color = models.CharField(max_length=7, default="#6c757d")
    logo_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name
