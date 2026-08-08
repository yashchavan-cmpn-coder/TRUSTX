from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

from organization.models import Organization
from .models import Document
from .forms import DocumentUploadForm
from .security import verify_document_integrity

import hashlib


# -----------------------------
# API Verification
# -----------------------------
def verify_document(request, doc_id):

    status, message = verify_document_integrity(doc_id)

    return JsonResponse({
        "document_id": doc_id,
        "status": status,
        "message": message
    })


# -----------------------------
# Upload Document
# -----------------------------
@login_required
def upload_document(request):

    try:
        org = Organization.objects.get(
            user=request.user
        )

    except Organization.DoesNotExist:

        return render(
            request,
            "documents/upload.html",
            {
                "error": "No organization linked with this account."
            }
        )

    if org.status != "Verified":

        return render(
            request,
            "documents/upload.html",
            {
                "error": "Your organization is not verified yet."
            }
        )

    if request.method == "POST":

        form = DocumentUploadForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            doc = form.save(commit=False)

            doc.organization = org

            file_obj = request.FILES["file"]

            file_data = file_obj.read()

            file_obj.seek(0)

            doc.content_hash = hashlib.sha256(
                file_data
            ).hexdigest()

            last_doc = Document.objects.filter(
                organization=org
            ).order_by("-chain_index").first()

            if last_doc:

                doc.previous_hash = (
                    last_doc.content_hash
                )

                doc.chain_index = (
                    last_doc.chain_index + 1
                )

            else:

                doc.previous_hash = "GENESIS"
                doc.chain_index = 0

            doc.save()

            return redirect(
                "my_documents"
            )

    else:

        form = DocumentUploadForm()

    return render(
        request,
        "documents/upload.html",
        {
            "form": form
        }
    )


# -----------------------------
# My Documents
# -----------------------------
@login_required
def my_documents(request):

    if request.user.is_superuser:

        documents = Document.objects.all()

    else:

        try:

            org = Organization.objects.get(
                user=request.user
            )

            documents = Document.objects.filter(
                organization=org
            )

        except Organization.DoesNotExist:

            documents = []

    return render(
        request,
        "documents/my_documents.html",
        {
            "documents": documents
        }
    )


# -----------------------------
# Revoke Document
# -----------------------------
@login_required
def revoke_document(request, doc_id):

    try:

        document = Document.objects.get(
            id=doc_id
        )

        document.status = "Revoked"

        document.save()

    except Document.DoesNotExist:

        pass

    return redirect(
        "my_documents"
    )