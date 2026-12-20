from django.urls import path
from . import views

urlpatterns = [
    # Public property pages
    path('', views.property_list, name='property_list'),
    path('<int:pk>/', views.property_detail, name='property_detail'),

    # Admin pages
    path('admin-panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/users/', views.admin_users, name='admin_users'),
    path('admin-panel/users/<int:pk>/approve/', views.admin_approve_broker, name='admin_approve_broker'),
    path('admin-panel/users/<int:pk>/delete/', views.admin_delete_user, name='admin_delete_user'),
    path('admin-panel/properties/', views.admin_properties, name='admin_properties'),
    path('admin-panel/properties/<int:pk>/verify/', views.admin_verify_property, name='admin_verify_property'),
    path('admin-panel/properties/<int:pk>/delete/', views.admin_delete_property, name='admin_delete_property'),

    # Owner pages
    path('owner/dashboard/', views.owner_dashboard, name='owner_dashboard'),
    path('owner/property/add/', views.owner_add_property, name='owner_add_property'),
    path('owner/property/<int:pk>/edit/', views.owner_edit_property, name='owner_edit_property'),
    path('owner/property/<int:pk>/delete/', views.owner_delete_property, name='owner_delete_property'),
    path('owner/bookings/', views.owner_bookings, name='owner_bookings'),
    path('owner/bookings/<int:pk>/<str:action>/', views.owner_booking_action, name='owner_booking_action'),

    # Broker pages
    path('broker/dashboard/', views.broker_dashboard, name='broker_dashboard'),
    path('broker/property/<int:pk>/verify/', views.broker_verify_property, name='broker_verify_property'),
    path('broker/commissions/', views.broker_commissions, name='broker_commissions'),
    path('broker/commissions/<int:pk>/paid/', views.broker_mark_paid, name='broker_mark_paid'),
]