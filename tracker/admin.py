from django.contrib import admin
from .models import Package

@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('tracking_id', 'current_status', 'destination', 'created_at')
    search_fields = ('tracking_id',)