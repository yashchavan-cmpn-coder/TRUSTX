from django.urls import path
from . import views

urlpatterns=[
    path('verify/<uuid:doc_id>/', views.verify_document, name='verify_document'),
    path('upload/', views.upload_document, name='upload_document'),
    path(
        "upload/",
        views.upload_document,
        name="upload_document"
    ),

    path(
        "my-documents/",
        views.my_documents,
        name="my_documents"
    ),

    path(
        "revoke/<int:doc_id>/",
        views.revoke_document,
        name="revoke_document"
    ),
]



