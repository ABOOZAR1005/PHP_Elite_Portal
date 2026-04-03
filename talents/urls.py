from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_view, name='landing'),
    path('login-redirect/', views.login_redirect, name='login_redirect'),
    path('register/expert/', views.register_expert, name='register_expert'),
    path('register/recruiter/', views.register_recruiter, name='register_recruiter'),
    path('test/', views.php_test, name='php_test'),
    path('dashboard/', views.expert_dashboard, name='expert_dashboard'),
    path('talents/', views.talent_list, name='talent_list'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('expert/<int:pk>/', views.expert_detail, name='expert_detail'),
]