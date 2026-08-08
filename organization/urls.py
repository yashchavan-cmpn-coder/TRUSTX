from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.organization_register, name='organization_register'),
    path('dashboard/', views.org_dashboard, name='org_dashboard'),
]