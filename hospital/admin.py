from django.contrib import admin
from .models import Hospital, Treatment, HospitalTreatmentCost, Doctor, UserProfile, HospitalVisit

# ==========================================
# HOSPITAL ADMIN
# ==========================================

@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'rating', 'is_government', 'insurance_supported', 'emergency_24x7')
    list_filter = ('city', 'is_government', 'insurance_supported', 'emergency_24x7', 'icu_available', 'nicu_available')
    search_fields = ('name', 'city', 'address')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'city', 'address', 'phone')
        }),
        ('Ratings & Services', {
            'fields': ('rating',)
        }),
        ('Hospital Type', {
            'fields': ('is_government',)
        }),
        ('Insurance & Emergency', {
            'fields': ('insurance_supported', 'emergency_24x7')
        }),
        ('Facilities', {
            'fields': ('icu_available', 'nicu_available')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


# ==========================================
# TREATMENT ADMIN
# ==========================================

@admin.register(Treatment)
class TreatmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at',)


# ==========================================
# HOSPITAL TREATMENT COST ADMIN
# ==========================================

@admin.register(HospitalTreatmentCost)
class HospitalTreatmentCostAdmin(admin.ModelAdmin):
    list_display = ('hospital', 'treatment', 'min_cost', 'max_cost', 'average_cost')
    list_filter = ('hospital__city', 'treatment', 'created_at')
    search_fields = ('hospital__name', 'treatment__name')
    readonly_fields = ('created_at', 'updated_at', 'average_cost')
    
    fieldsets = (
        ('Hospital & Treatment', {
            'fields': ('hospital', 'treatment')
        }),
        ('Cost Information', {
            'fields': ('min_cost', 'max_cost', 'average_cost')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


# ==========================================
# DOCTOR ADMIN
# ==========================================

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'hospital', 'specialization', 'experience', 'rating')
    list_filter = ('hospital__city', 'specialization', 'experience', 'rating')
    search_fields = ('name', 'specialization', 'hospital__name')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Doctor Information', {
            'fields': ('name', 'specialization', 'hospital')
        }),
        ('Credentials', {
            'fields': ('experience', 'rating')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


# ==========================================
# USER PROFILE ADMIN
# ==========================================

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'blood_group', 'qr_token', 'created_at')
    list_filter = ('blood_group', 'age', 'created_at')
    search_fields = ('name', 'qr_token', 'allergies', 'chronic_conditions')
    readonly_fields = ('qr_token', 'created_at', 'updated_at', 'qr_image_preview')
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'age', 'blood_group')
        }),
        ('Medical Information', {
            'fields': ('allergies', 'chronic_conditions', 'medications')
        }),
        ('QR Profile', {
            'fields': ('qr_token', 'qr_image', 'qr_image_preview'),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def qr_image_preview(self, obj):
        """Display QR image preview in admin."""
        if obj.qr_image:
            from django.utils.html import format_html
            return format_html(
                '<img src="{}" style="max-width: 200px; max-height: 200px;" />',
                obj.qr_image.url
            )
        return "No QR code generated"
    qr_image_preview.short_description = "QR Code Preview"


# ==========================================
# ADMIN SITE CUSTOMIZATION
# ==========================================

# Register HospitalVisit Model
@admin.register(HospitalVisit)
class HospitalVisitAdmin(admin.ModelAdmin):
    list_display = ('user_profile', 'hospital', 'treatment', 'visit_date', 'doctor_name')
    list_filter = ('visit_date', 'hospital', 'treatment')
    search_fields = ('user_profile__name', 'hospital__name', 'doctor_name')
    readonly_fields = ('visit_date', 'created_at', 'updated_at')
    ordering = ('-visit_date',)
    
    fieldsets = (
        ('Patient & Hospital', {
            'fields': ('user_profile', 'hospital')
        }),
        ('Visit Details', {
            'fields': ('treatment', 'visit_date', 'doctor_name', 'purpose', 'notes')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

admin.site.site_header = "MediCompare+ Administration"
admin.site.site_title = "MediCompare+ Admin"
admin.site.index_title = "Welcome to MediCompare+ Admin Panel"

