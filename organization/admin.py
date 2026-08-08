from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Organization

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('organization_name', 'organization_type', 'status', 'created_at')
    list_filter = ('status', 'organization_type')
    search_fields = ('organization_name', 'email')