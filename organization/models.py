from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class Organization(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Verified', 'Verified'),
        ('Rejected', 'Rejected'),
    ]

    TYPE_CHOICES = [
        ('College', 'College'),
        ('University', 'University'),
        ('Company', 'Company'),
        ('Institute', 'Institute'),
        ('Government', 'Government'),
        ('Other', 'Other'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    organization_name = models.CharField(max_length=255)
    organization_type = models.CharField(max_length=50, choices=TYPE_CHOICES)

    email = models.EmailField()
    phone = models.CharField(max_length=15)

    address = models.TextField()
    website = models.URLField(blank=True, null=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.organization_name