from django.urls import path
from . import views

urlpatterns = [
    path('', views.verify_document, name='verify_document'),
]