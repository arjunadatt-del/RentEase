from django.db import models
from django.conf import settings


class Property(models.Model):

    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Rented', 'Rented'),
        ('Pending', 'Pending'),
    ]

    TYPE_CHOICES = [
        ('Apartment', 'Apartment'),
        ('House', 'House'),
        ('Villa', 'Villa'),
        ('Studio', 'Studio'),
        ('PG', 'PG/Hostel'),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_properties',
        limit_choices_to={'role': 'Owner'}
    )

    broker = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='managed_properties',
        limit_choices_to={'role': 'Broker'}
    )

    title = models.CharField(max_length=100)
    location = models.CharField(max_length=150)
    property_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default='Apartment'
    )

    rent = models.DecimalField(max_digits=10, decimal_places=2)
    bedrooms = models.PositiveIntegerField(default=1)
    bathrooms = models.PositiveIntegerField(default=1)

    amenities = models.TextField(blank=True)
    description = models.TextField(blank=True)

    image = models.ImageField(
        upload_to='properties/',
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Properties'

    def __str__(self):
        return f"{self.title} — {self.location} (₹{self.rent}/mo)"

    def amenity_list(self):
        return [
            a.strip()
            for a in self.amenities.split(',')
            if a.strip()
        ]

# Create your models here.
