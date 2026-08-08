from documents.models import Document
from django.shortcuts import render
from audit.models import VerificationLog


def verify_document(request):

    document = None
    integrity = None

    if request.method == "POST":

        trustx_id = request.POST.get("trustx_id")

        try:

            document = Document.objects.get(
                trustx_id=trustx_id
            )

            integrity = document.verify_integrity()

            VerificationLog.objects.create(
                document=document,
                trustx_id=document.trustx_id,
                result="Genuine" if integrity else "Tampered"
            )

        except Document.DoesNotExist:

            document = None

    return render(
        request,
        "verification/verify.html",
        {
            "document": document,
            "integrity": integrity
        }
    )