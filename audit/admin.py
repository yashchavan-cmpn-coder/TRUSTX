from django.contrib import admin

# Register your models here.

from .models import VerificationLog

admin.site.register(VerificationLog)