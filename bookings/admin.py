from django.contrib import admin
from .models import Booking, Feedback, BrokerCommission


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['pk', 'user', 'property', 'start_date', 'end_date', 'status']
    list_filter = ['status']


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['user', 'property', 'rating', 'created_at']


@admin.register(BrokerCommission)
class BrokerCommissionAdmin(admin.ModelAdmin):
    list_display = [
        'broker', 'booking', 'commission_amount',
        'commission_date', 'status'
    ]
    list_filter = ['status']

# Register your models here.
