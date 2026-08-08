from django.urls import path
from . import views

urlpatterns = [

    path(
        'add/',
        views.add_subject,
        name='add_subject'
    ),

    path(
        'list/',
        views.subject_list,
        name='subject_list'
    ),
]