from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('home/', views.home, name='home'),
    path('login/', LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),
    path('tenant/', views.tenant_dashboard, name='tenant_dashboard'),
    path('tenant/add/', views.add_rental, name='add_rental'),
    path('owner/', views.owner_dashboard, name='owner_dashboard'),
    path('properties/', views.properties, name='properties'),
    path('property/<int:pk>/', views.property_single, name='property_single'),
    path('services/', views.services, name='services'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
