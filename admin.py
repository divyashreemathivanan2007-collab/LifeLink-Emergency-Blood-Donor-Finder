from django.contrib import admin
from .models import Donor ,EmergencyRequest

@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('name', 'blood_group', 'city', 'pincode', 'phone', 'is_available')
    list_filter = ('blood_group', 'city', 'is_available')
    list_editable = ('is_available',)
    search_fields = ('name', 'city', 'blood_group')

@admin.register(EmergencyRequest)
class EmergencyRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'blood_group', 'city', 'pincode','units', 'contact_phone','created_at', 'is_active')
    list_filter = ('blood_group', 'city', 'is_active')
    search_fields = ('name', 'city', 'pincode','contact_phone')

# Register your models here.
