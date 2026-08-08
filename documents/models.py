from django.db import models
from organization.models import Organization
import uuid
import hashlib
import qrcode

from io import BytesIO
from django.core.files import File
from django.utils.timezone import now
from subjects.models import Subject

class Document(models.Model):

    document_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="documents",
        null=True,
        blank=True
    )

    trustx_id = models.CharField(
        max_length=20,
        null=True,
        blank=True
    )

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=255)

    file = models.FileField(
        upload_to='documents/'
    )

    qr_code = models.ImageField(
        upload_to='qr_codes/',
        blank=True,
        null=True
    )

    content_hash = models.CharField(max_length=256)

    previous_hash = models.CharField(
        max_length=256,
        blank=True,
        null=True
    )

    chain_index = models.IntegerField(default=0)

    status = models.CharField(
        max_length=20,
        choices=[
            ('Issued', 'Issued'),
            ('Revoked', 'Revoked')
        ],
        default='Issued'
    )

    created_at = models.DateTimeField(default=now)

    def save(self, *args, **kwargs):

        # Generate TrustX ID
        if not self.trustx_id:

            last_doc = Document.objects.order_by('-id').first()

            if last_doc:
                next_id = last_doc.id + 1
            else:
                next_id = 1

            self.trustx_id = f"TX-{next_id:06d}"

        # Generate Hash
        base_string = (
            f"{self.title}"
            f"{self.organization_id}"
            f"{self.created_at}"
        )

        self.content_hash = hashlib.sha256(
            base_string.encode()
        ).hexdigest()

        # Blockchain Link
        last_doc = Document.objects.filter(
            organization=self.organization
        ).order_by('-chain_index').first()

        if last_doc and last_doc.pk != self.pk:
            self.previous_hash = last_doc.content_hash
            self.chain_index = last_doc.chain_index + 1
        else:
            self.previous_hash = "GENESIS"
            self.chain_index = 0

        super().save(*args, **kwargs)

        # QR Generation
        if not self.qr_code:

            verification_url = (
                f"http://127.0.0.1:8080/verify/{self.trustx_id}/"
            )

            qr = qrcode.make(verification_url)

            buffer = BytesIO()

            qr.save(buffer, format='PNG')

            self.qr_code.save(
                f"{self.trustx_id}.png",
                File(buffer),
                save=False
            )

            super().save(update_fields=['qr_code'])

    def verify_integrity(self):

        base_string = (
            f"{self.title}"
            f"{self.organization_id}"
            f"{self.created_at}"
        )

        current_hash = hashlib.sha256(
            base_string.encode()
        ).hexdigest()

        return current_hash == self.content_hash

    def __str__(self):
        return f"{self.trustx_id} - {self.title}"