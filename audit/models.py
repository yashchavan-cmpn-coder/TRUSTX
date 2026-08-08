from django.db import models

# Create your models here.
from django.db import models
from documents.models import Document


class VerificationLog(models.Model):

    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE
    )

    trustx_id = models.CharField(
        max_length=20
    )

    verified_at = models.DateTimeField(
        auto_now_add=True
    )

    result = models.CharField(
        max_length=20
    )

    def __str__(self):
        return self.trustx_id