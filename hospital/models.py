from django.db import models
from django.contrib.auth.models import User
import uuid

# ==========================================
# HOSPITAL MODEL
# ==========================================
class Hospital(models.Model):
    """
    Represents a hospital with its details, facilities, and ratings.
    """
    name = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    rating = models.FloatField(default=0.0)  # 0-5 scale
    is_government = models.BooleanField(default=False)
    insurance_supported = models.BooleanField(default=True)
    emergency_24x7 = models.BooleanField(default=True)
    icu_available = models.BooleanField(default=False)
    nicu_available = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.city}"

    class Meta:
        ordering = ['-rating']
        verbose_name = 'Hospital'
        verbose_name_plural = 'Hospitals'


# ==========================================
# TREATMENT MODEL
# ==========================================
class Treatment(models.Model):
    """
    Represents a medical treatment/procedure offered by hospitals.
    """
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


# ==========================================
# HOSPITAL TREATMENT COST MODEL
# ==========================================
class HospitalTreatmentCost(models.Model):
    """
    Represents the cost range for a specific treatment at a hospital.
    Links Hospital and Treatment with pricing information.
    """
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='treatment_costs')
    treatment = models.ForeignKey(Treatment, on_delete=models.CASCADE, related_name='hospital_costs')
    min_cost = models.IntegerField()  # Minimum cost in INR
    max_cost = models.IntegerField()  # Maximum cost in INR
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.hospital.name} - {self.treatment.name}"

    def average_cost(self):
        """Calculate average cost for this treatment."""
        return (self.min_cost + self.max_cost) // 2

    class Meta:
        unique_together = ('hospital', 'treatment')
        ordering = ['min_cost']
        verbose_name = 'Hospital Treatment Cost'
        verbose_name_plural = 'Hospital Treatment Costs'


# ==========================================
# DOCTOR MODEL
# ==========================================
class Doctor(models.Model):
    """
    Represents a doctor working at a hospital with their specialization.
    """
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='doctors')
    name = models.CharField(max_length=255)
    specialization = models.CharField(max_length=255)
    experience = models.IntegerField()  # Years of experience
    rating = models.FloatField(default=0.0)  # 0-5 scale
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Dr. {self.name} - {self.specialization}"

    class Meta:
        ordering = ['-rating']
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'


# ==========================================
# USER PROFILE MODEL (FOR QR SYSTEM)
# ==========================================
class UserProfile(models.Model):
    """
    Stores user medical profile for QR code generation.
    QR code links to /qr/<token>/ URL to view this profile.
    """
    name = models.CharField(max_length=255)
    age = models.IntegerField()
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='medical_profile', null=True, blank=True)
    blood_group = models.CharField(
        max_length=5,
        choices=[
            ('A+', 'A+'),
            ('A-', 'A-'),
            ('B+', 'B+'),
            ('B-', 'B-'),
            ('AB+', 'AB+'),
            ('AB-', 'AB-'),
            ('O+', 'O+'),
            ('O-', 'O-'),
        ]
    )
    allergies = models.TextField(blank=True, null=True, help_text="List allergies separated by commas")
    chronic_conditions = models.TextField(blank=True, null=True, help_text="List conditions separated by commas")
    medications = models.TextField(blank=True, null=True, help_text="List current medications separated by commas")
    qr_token = models.CharField(max_length=100, unique=True, editable=False)  # Unique token for QR URL
    qr_image = models.ImageField(upload_to='qr/', blank=True, null=True)  # QR code image
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_updated = models.DateTimeField(auto_now=True)  # Track last update time

    def __str__(self):
        return f"{self.name} - {self.blood_group}"

    def save(self, *args, **kwargs):
        """Generate unique token if not already set."""
        if not self.qr_token:
            self.qr_token = str(uuid.uuid4())[:12]
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'


# ==========================================
# HOSPITAL VISIT HISTORY MODEL
# ==========================================
class HospitalVisit(models.Model):
    """
    Tracks hospital visits for patients with timestamp, treatment, and notes.
    Shows complete visit history by date.
    """
    user_profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='hospital_visits')
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='patient_visits')
    treatment = models.ForeignKey(Treatment, on_delete=models.SET_NULL, null=True, blank=True)
    visit_date = models.DateTimeField(auto_now_add=True)  # Auto-set on creation
    doctor_name = models.CharField(max_length=255, blank=True, null=True)
    purpose = models.TextField(blank=True, null=True, help_text="Reason for visit")
    notes = models.TextField(blank=True, null=True, help_text="Doctor's notes or follow-up info")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user_profile.name} → {self.hospital.name} ({self.visit_date.date()})"

    class Meta:
        ordering = ['-visit_date']
        verbose_name = 'Hospital Visit'
        verbose_name_plural = 'Hospital Visits'

