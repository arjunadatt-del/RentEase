from django.urls import path
from . import views

urlpatterns = [
    path('property-listing/', views.property_listing_report, name='report_property_listing'),
    path('broker-commission/', views.broker_commission_report, name='report_broker_commission'),
    path('user-booking/', views.user_booking_report, name='report_user_booking'),
    path('feedback-rating/', views.feedback_rating_report, name='report_feedback_rating'),
    path('system-activity/', views.system_activity_report, name='report_system_activity'),
    path('owner-income/', views.owner_income_report, name='report_owner_income'),
]