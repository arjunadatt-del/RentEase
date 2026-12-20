from django.contrib import admin
from .models import Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'owner',
        'location',
        'rent',
        'property_type',
        'status',
        'is_verified',
    )

    list_filter = ('status', 'property_type', 'is_verified')
    search_fields = ('title', 'location', 'owner__username')

# Register your models here.
