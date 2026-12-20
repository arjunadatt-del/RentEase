from django.urls import path
from . import views
urlpatterns = [
    path('',views.home, name='home'),
    path('login/',views.login_view,name='login'),
    path('register/',views.register_view,name='register'),
    path('logout/',views.logout_view,name='logout'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('inbox/', views.inbox, name='inbox'),
    path('inbox/send/', views.send_message, name='send_message'),
    path('inbox/send/<int:receiver_id>/', views.send_message, name='send_message_to'),
    path('inbox/<int:pk>/', views.message_detail, name='message_detail'),
    path('notifications/', views.notifications, name='notifications'),
]