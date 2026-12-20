from django.db import models
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver


class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    property = models.ForeignKey(
        'properties.Property',
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    start_date = models.DateField()
    end_date = models.DateField()

    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Booking #{self.pk} — {self.user} → {self.property.title}"

    def duration_months(self):
        delta = self.end_date - self.start_date
        return round(delta.days / 30, 1)

    def total_rent(self):
        return round(float(self.property.rent) * self.duration_months(), 2)


class Feedback(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='feedbacks'
    )

    property = models.ForeignKey(
        'properties.Property',
        on_delete=models.CASCADE,
        related_name='feedbacks'
    )

    rating = models.PositiveSmallIntegerField(
        choices=[(i, i) for i in range(1, 6)]
    )

    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ('user', 'property')

    def __str__(self):
        return f"{self.user} rated {self.property.title}: {self.rating}/5"


class BrokerCommission(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Paid', 'Paid'),
    ]

    broker = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='commissions',
        limit_choices_to={'role': 'Broker'}
    )

    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name='commission'
    )

    commission_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    commission_date = models.DateField(auto_now_add=True)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    def __str__(self):
        return f"Commission #{self.pk} — {self.broker} (₹{self.commission_amount})"


@receiver(post_save, sender=Booking)
def create_commission_on_confirm(sender, instance, **kwargs):

    if instance.status == 'Confirmed' and instance.property.broker:
        BrokerCommission.objects.get_or_create(
            booking=instance,
            defaults={
                'broker': instance.property.broker,
                'commission_amount': round(
                    float(instance.property.rent) * 0.10, 2
                ),
            }
        )

    from accounts.models import Notification

    Notification.objects.create(
        user=instance.user,
        message=f"Your booking for '{instance.property.title}' is now {instance.status}."
    )

# Create your models here.
