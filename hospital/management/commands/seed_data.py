"""
Management command to seed the database with fake data.
Run with: python manage.py seed_data
"""

from django.core.management.base import BaseCommand
from django.utils.timezone import now
from hospital.models import Hospital, Treatment, HospitalTreatmentCost, Doctor, UserProfile
import random

# ==========================================
# FAKE DATA LISTS
# ==========================================

HOSPITAL_NAMES = [
    "Apollo Hospital", "Fortis Hospital", "Max Healthcare", "Manipal Hospital",
    "Narayana Health", "Aster Hospital", "Jindal Healthcare", "Vibhuti Hospital",
    "Sakra Hospital", "Gleneagles Hospital"
]

TREATMENTS = [
    "C-section",
    "Angioplasty",
    "Appendix surgery",
    "Gallbladder removal",
    "Knee replacement",
    "Kidney stone removal",
    "Bypass surgery",
    "Dialysis"
]

DOCTOR_NAMES = [
    ("Dr. Rajesh Sharma", "Cardiology"),
    ("Dr. Priya Patel", "Gynecology"),
    ("Dr. Amit Kumar", "Orthopedics"),
    ("Dr. Neha Singh", "General Surgery"),
    ("Dr. Vikram Reddy", "Neurology"),
    ("Dr. Sneha Gupta", "Pediatrics"),
    ("Dr. Arjun Verma", "Cardiothoracic Surgery"),
    ("Dr. Anjali Nair", "Nephrology"),
    ("Dr. Sanjay Desai", "Gastroenterology"),
    ("Dr. Kavya Malhotra", "Radiology"),
    ("Dr. Rohit Singh", "Oncology"),
    ("Dr. Meera Iyer", "Dermatology"),
    ("Dr. Arun Pillai", "ENT"),
    ("Dr. Divya Chakraborty", "Psychiatry"),
    ("Dr. Nikhil Kapoor", "Orthopedic Surgery"),
]

# ==========================================
# COMMAND CLASS
# ==========================================

class Command(BaseCommand):
    help = 'Seeds the database with fake hospital, treatment, doctor, and user profile data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting database seed...'))

        # Clear existing data (optional - comment out to preserve data)
        # Hospital.objects.all().delete()
        # Treatment.objects.all().delete()
        # Doctor.objects.all().delete()
        # UserProfile.objects.all().delete()

        try:
            # STEP 1: Create Treatments
            self.stdout.write('Creating treatments...')
            treatments_objs = []
            for treatment_name in TREATMENTS:
                treatment, created = Treatment.objects.get_or_create(
                    name=treatment_name,
                    defaults={'description': f'Medical treatment: {treatment_name}'}
                )
                treatments_objs.append(treatment)
                if created:
                    self.stdout.write(f'  ✓ Created treatment: {treatment_name}')
            
            # STEP 2: Create Hospitals
            self.stdout.write('Creating hospitals...')
            hospitals = []
            for i, hospital_name in enumerate(HOSPITAL_NAMES):
                hospital, created = Hospital.objects.get_or_create(
                    name=hospital_name,
                    defaults={
                        'city': 'Bangalore',
                        'address': f'{i*100}, Hospital Street, Indiranagar, Bangalore - 560038',
                        'phone': f'080-{random.randint(40000000, 49999999)}',
                        'rating': round(random.uniform(3.5, 5.0), 1),
                        'is_government': random.choice([True, False]),
                        'insurance_supported': random.choice([True, True, False]),
                        'emergency_24x7': random.choice([True, True, False]),
                        'icu_available': random.choice([True, True, False]),
                        'nicu_available': random.choice([True, False, False]),
                    }
                )
                hospitals.append(hospital)
                if created:
                    self.stdout.write(f'  ✓ Created hospital: {hospital_name}')
            
            # STEP 3: Create Hospital Treatment Costs
            self.stdout.write('Creating hospital treatment costs...')
            cost_count = 0
            for hospital in hospitals:
                # Assign 5-7 random treatments to each hospital
                selected_treatments = random.sample(treatments_objs, k=random.randint(5, 7))
                
                for treatment in selected_treatments:
                    # Define cost ranges for different treatments
                    treatment_costs = {
                        'C-section': (80000, 150000),
                        'Angioplasty': (200000, 400000),
                        'Appendix surgery': (50000, 100000),
                        'Gallbladder removal': (60000, 120000),
                        'Knee replacement': (400000, 700000),
                        'Kidney stone removal': (40000, 80000),
                        'Bypass surgery': (500000, 900000),
                        'Dialysis': (5000, 15000),  # Per session
                    }
                    
                    min_cost, max_cost = treatment_costs.get(
                        treatment.name,
                        (50000, 200000)  # Default range
                    )
                    
                    # Add slight variation per hospital
                    variation = random.uniform(0.8, 1.2)
                    min_cost = int(min_cost * variation)
                    max_cost = int(max_cost * variation)
                    
                    cost, created = HospitalTreatmentCost.objects.get_or_create(
                        hospital=hospital,
                        treatment=treatment,
                        defaults={
                            'min_cost': min_cost,
                            'max_cost': max_cost,
                        }
                    )
                    if created:
                        cost_count += 1
            
            self.stdout.write(f'  ✓ Created {cost_count} hospital treatment costs')
            
            # STEP 4: Create Doctors
            self.stdout.write('Creating doctors...')
            doctor_count = 0
            for hospital in hospitals:
                # Assign 1-2 doctors to each hospital
                num_doctors = random.randint(1, 2)
                selected_doctors = random.sample(DOCTOR_NAMES, k=num_doctors)
                
                for doctor_name, specialization in selected_doctors:
                    doctor, created = Doctor.objects.get_or_create(
                        hospital=hospital,
                        name=doctor_name,
                        specialization=specialization,
                        defaults={
                            'experience': random.randint(5, 25),
                            'rating': round(random.uniform(3.5, 5.0), 1),
                        }
                    )
                    if created:
                        doctor_count += 1
            
            self.stdout.write(f'  ✓ Created {doctor_count} doctors')
            
            # STEP 5: Create User Profiles with QR tokens
            self.stdout.write('Creating user profiles...')
            user_profiles = [
                {
                    'name': 'Raj Kumar',
                    'age': 45,
                    'blood_group': 'A+',
                    'allergies': 'Penicillin, Shellfish',
                    'chronic_conditions': 'Hypertension, Type 2 Diabetes',
                    'medications': 'Atenolol, Metformin, Atorvastatin',
                },
                {
                    'name': 'Priya Sharma',
                    'age': 32,
                    'blood_group': 'B-',
                    'allergies': 'Aspirin, Latex',
                    'chronic_conditions': 'Asthma, Anxiety',
                    'medications': 'Salbutamol inhaler, Sertraline',
                },
            ]
            
            for profile_data in user_profiles:
                user_profile, created = UserProfile.objects.get_or_create(
                    name=profile_data['name'],
                    defaults={
                        'age': profile_data['age'],
                        'blood_group': profile_data['blood_group'],
                        'allergies': profile_data['allergies'],
                        'chronic_conditions': profile_data['chronic_conditions'],
                        'medications': profile_data['medications'],
                    }
                )
                if created:
                    self.stdout.write(f'  ✓ Created user profile: {profile_data["name"]} (Token: {user_profile.qr_token})')
            
            self.stdout.write(self.style.SUCCESS('✅ Database seeding completed successfully!'))
            self.stdout.write('\nSummary:')
            self.stdout.write(f'  • Treatments: {Treatment.objects.count()}')
            self.stdout.write(f'  • Hospitals: {Hospital.objects.count()}')
            self.stdout.write(f'  • Hospital-Treatment Mappings: {HospitalTreatmentCost.objects.count()}')
            self.stdout.write(f'  • Doctors: {Doctor.objects.count()}')
            self.stdout.write(f'  • User Profiles: {UserProfile.objects.count()}')
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Error during seeding: {str(e)}'))
