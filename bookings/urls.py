from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('book/<int:pk>/', views.book_property, name='book_property'),
    path('cancel/<int:pk>/', views.cancel_booking, name='cancel_booking'),
    path('feedback/<int:property_pk>/', views.submit_feedback, name='submit_feedback'),
]