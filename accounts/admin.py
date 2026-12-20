from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username', 'email', 'role', 'phone',
        'is_approved', 'is_staff', 'is_superuser'
    )

    list_filter = ('role', 'is_approved', 'is_staff')

    fieldsets = UserAdmin.fieldsets + (
        ('RentEase Information', {
            'fields': ('role', 'phone', 'is_approved'),
        }),
    )

# Register your models here.
