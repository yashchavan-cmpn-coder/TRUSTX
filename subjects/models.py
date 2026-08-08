from django.db import models

# Create your models here.
from django.db import models
from organization.models import Organization


class Subject(models.Model):

    SUBJECT_TYPES = [
        ('Student', 'Student'),
        ('Employee', 'Employee'),
        ('Citizen', 'Citizen'),
        ('Vendor', 'Vendor'),
        ('Other', 'Other'),
    ]

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE
    )

    trustx_subject_id = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(
        max_length=255
    )

    reference_id = models.CharField(
        max_length=100
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    subject_type = models.CharField(
        max_length=20,
        choices=SUBJECT_TYPES
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.trustx_subject_id} - {self.name}"