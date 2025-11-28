from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.db.models import Q, Min, Max, Avg
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Hospital, Treatment, HospitalTreatmentCost, Doctor, UserProfile, HospitalVisit
from .utils import generate_qr_code

# ==========================================
# HOME PAGE VIEW
# ==========================================
@login_required(login_url='hospital:root_login')
def home(request):

    treatments = Treatment.objects.all()[:8]
    featured_hospitals = Hospital.objects.filter(rating__gte=4.0)[:6]
    
    context = {
        'treatments': treatments,
        'featured_hospitals': featured_hospitals,
    }
    return render(request, 'hospital/home.html', context)


# ==========================================
# TREATMENT SEARCH & RESULTS VIEW
# ==========================================
def search_results(request):
    """
    Search hospitals by treatment with filtering options.
    """
    search_query = request.GET.get('treatment', '')
    sort_by = request.GET.get('sort', 'rating')  # rating, low_cost, high_cost
    
    # Filter by government status
    is_government = request.GET.get('government')
    # Filter by insurance support
    insurance_supported = request.GET.get('insurance')
    # Filter by ICU availability
    icu_available = request.GET.get('icu')
    # Filter by 24/7 emergency
    emergency_24x7 = request.GET.get('emergency')
    
    # Start with all treatments matching search query
    treatments = Treatment.objects.filter(name__icontains=search_query)
    
    # Get hospital treatment costs for matching treatments
    costs = HospitalTreatmentCost.objects.filter(treatment__in=treatments).select_related('hospital', 'treatment')
    
    # Apply hospital filters
    if is_government:
        costs = costs.filter(hospital__is_government=True)
    
    if insurance_supported:
        costs = costs.filter(hospital__insurance_supported=True)
    
    if icu_available:
        costs = costs.filter(hospital__icu_available=True)
    
    if emergency_24x7:
        costs = costs.filter(hospital__emergency_24x7=True)
    
    # Extract unique hospitals and sort
    hospitals_dict = {}
    for cost in costs:
        hospital_id = cost.hospital.id
        if hospital_id not in hospitals_dict:
            hospitals_dict[hospital_id] = {
                'hospital': cost.hospital,
                'treatments': [],
                'min_overall_cost': float('inf'),
                'max_overall_cost': 0,
                'avg_cost': 0,
            }
        hospitals_dict[hospital_id]['treatments'].append(cost)
        hospitals_dict[hospital_id]['min_overall_cost'] = min(
            hospitals_dict[hospital_id]['min_overall_cost'],
            cost.min_cost
        )
        hospitals_dict[hospital_id]['max_overall_cost'] = max(
            hospitals_dict[hospital_id]['max_overall_cost'],
            cost.max_cost
        )
    
    # Calculate average cost
    for hospital_id, data in hospitals_dict.items():
        total = sum(cost.average_cost() for cost in data['treatments'])
        data['avg_cost'] = total // len(data['treatments']) if data['treatments'] else 0
    
    # Convert to list for sorting
    results = list(hospitals_dict.values())
    
    # Apply sorting
    if sort_by == 'low_cost':
        results.sort(key=lambda x: x['min_overall_cost'])
    elif sort_by == 'high_cost':
        results.sort(key=lambda x: x['max_overall_cost'], reverse=True)
    else:  # Default: rating
        results.sort(key=lambda x: x['hospital'].rating, reverse=True)
    
    context = {
        'search_query': search_query,
        'results': results,
        'sort_by': sort_by,
        'is_government': is_government,
        'insurance_supported': insurance_supported,
        'icu_available': icu_available,
        'emergency_24x7': emergency_24x7,
    }
    return render(request, 'hospital/results.html', context)


# ==========================================
# HOSPITAL DETAIL VIEW
# ==========================================
def hospital_detail(request, hospital_id):
    """
    Display complete details of a hospital including doctors and treatment costs.
    """
    hospital = get_object_or_404(Hospital, id=hospital_id)
    doctors = hospital.doctors.all()
    treatment_costs = hospital.treatment_costs.all().select_related('treatment')
    
    context = {
        'hospital': hospital,
        'doctors': doctors,
        'treatment_costs': treatment_costs,
    }
    return render(request, 'hospital/hospital_detail.html', context)


# ==========================================
# HOSPITAL COMPARISON VIEW
# ==========================================
def compare_hospitals(request):
    """
    Compare 2-3 selected hospitals side by side.
    """
    hospital_ids = request.GET.getlist('hospitals')
    hospitals = Hospital.objects.filter(id__in=hospital_ids)
    
    # Prepare comparison data
    comparison_data = []
    for hospital in hospitals:
        doctors = hospital.doctors.all()
        avg_doctor_experience = doctors.aggregate(Avg('experience'))['experience__avg'] or 0
        avg_doctor_rating = doctors.aggregate(Avg('rating'))['rating__avg'] or 0
        
        comparison_data.append({
            'hospital': hospital,
            'doctors_count': doctors.count(),
            'avg_doctor_experience': int(avg_doctor_experience),
            'avg_doctor_rating': round(avg_doctor_rating, 1),
        })
    
    context = {
        'comparison_data': comparison_data,
        'hospital_count': len(hospitals),
    }
    return render(request, 'hospital/compare.html', context)


# ==========================================
# QR MEDICAL PROFILE VIEW
# ==========================================
def qr_profile_detail(request, token):
    """
    Display medical profile based on QR token.
    Shows name, blood group, allergies, conditions, and medications.
    """
    user_profile = get_object_or_404(UserProfile, qr_token=token)
    
    # Parse comma-separated fields
    allergies = [a.strip() for a in user_profile.allergies.split(',') if a.strip()] if user_profile.allergies else []
    conditions = [c.strip() for c in user_profile.chronic_conditions.split(',') if c.strip()] if user_profile.chronic_conditions else []
    medications = [m.strip() for m in user_profile.medications.split(',') if m.strip()] if user_profile.medications else []
    
    # Auto-suggest hospitals based on chronic conditions
    suggested_hospitals = []
    if conditions:
        condition_treatments = Treatment.objects.filter(name__icontains=conditions[0])
        suggested_costs = HospitalTreatmentCost.objects.filter(
            treatment__in=condition_treatments
        ).select_related('hospital')[:10]
        # Get unique hospitals using dict to avoid duplicates (SQLite doesn't support distinct('hospital'))
        seen_hospitals = {}
        for cost in suggested_costs:
            if cost.hospital.id not in seen_hospitals:
                seen_hospitals[cost.hospital.id] = cost.hospital
                if len(suggested_hospitals) >= 5:
                    break
        suggested_hospitals = list(seen_hospitals.values())
    
    # Get hospital visit history
    visit_history = user_profile.hospital_visits.all()[:10]  # Last 10 visits
    
    context = {
        'user_profile': user_profile,
        'allergies': allergies,
        'conditions': conditions,
        'medications': medications,
        'suggested_hospitals': suggested_hospitals,
        'visit_history': visit_history,
    }
    return render(request, 'hospital/qr_display.html', context)


# ==========================================
# QR GENERATION & DISPLAY VIEW
# ==========================================
def generate_qr_profile(request, profile_id):
    """
    Generate and display QR code for a user medical profile.
    """
    user_profile = get_object_or_404(UserProfile, id=profile_id)
    
    # Generate QR code if not already generated
    if not user_profile.qr_image:
        qr_url = request.build_absolute_uri(f'/qr/{user_profile.qr_token}/')
        user_profile.qr_image = generate_qr_code(user_profile.qr_token, qr_url)
        user_profile.save()
    
    context = {
        'user_profile': user_profile,
        'qr_url': request.build_absolute_uri(f'/qr/{user_profile.qr_token}/'),
    }
    return render(request, 'hospital/qr_generate.html', context)


# ==========================================
# API: ADD HOSPITAL TO COMPARISON (AJAX)
# ==========================================
@require_http_methods(["POST"])
def add_to_comparison(request):
    """
    AJAX endpoint to add hospital to comparison list.
    """
    hospital_id = request.POST.get('hospital_id')
    comparison_list = request.session.get('comparison', [])
    
    if hospital_id not in comparison_list:
        comparison_list.append(int(hospital_id))
    
    request.session['comparison'] = comparison_list
    
    return JsonResponse({
        'status': 'success',
        'count': len(comparison_list),
        'message': f'Hospital added. Total: {len(comparison_list)}'
    })


# ==========================================
# API: REMOVE FROM COMPARISON (AJAX)
# ==========================================
@require_http_methods(["POST"])
def remove_from_comparison(request):
    """
    AJAX endpoint to remove hospital from comparison list.
    """
    hospital_id = int(request.POST.get('hospital_id'))
    comparison_list = request.session.get('comparison', [])
    
    if hospital_id in comparison_list:
        comparison_list.remove(hospital_id)
    
    request.session['comparison'] = comparison_list
    
    return JsonResponse({
        'status': 'success',
        'count': len(comparison_list),
        'message': f'Hospital removed. Total: {len(comparison_list)}'
    })


# ==========================================
# API: GET COMPARISON LIST (AJAX)
# ==========================================
def get_comparison_list(request):
    """
    AJAX endpoint to get current comparison list.
    """
    comparison_list = request.session.get('comparison', [])
    hospitals = Hospital.objects.filter(id__in=comparison_list)
    
    hospital_data = [{
        'id': h.id,
        'name': h.name,
        'city': h.city,
        'rating': h.rating,
    } for h in hospitals]
    
    return JsonResponse({
        'hospitals': hospital_data,
        'count': len(hospital_data),
    })


# ==========================================
# MEDICAL REPORT UPLOAD & QR UPDATE VIEW
# ==========================================
@login_required(login_url='hospital:root_login')
def upload_report(request):
    """
    Handle medical report upload and update user profile.
    - If user (name + age) exists: update profile, keep same QR token
    - If user does not exist: create new profile, generate new QR
    """
    if request.method == 'GET':
        # Display upload form
        return render(request, 'hospital/upload_report.html')
    
    elif request.method == 'POST':
        # Get form data (name/age removed, using request.user instead)
        blood_group = request.POST.get('blood_group', '')
        allergies = request.POST.get('allergies', '').strip()
        chronic_conditions = request.POST.get('chronic_conditions', '').strip()
        medications = request.POST.get('medications', '').strip()
        
        # Validation
        if not blood_group:
            return render(request, 'hospital/upload_report.html', {
                'error': 'Please select a blood group'
            })
        
        # Get or create user profile tied to request.user
        is_new_user = False
        try:
            user_profile = request.user.userprofile
            action = 'updated'
        except UserProfile.DoesNotExist:
            # Create new profile for this user (using Django user's first_name/last_name as fallback for name)
            user_name = f"{request.user.first_name} {request.user.last_name}".strip() or request.user.username
            user_profile = UserProfile.objects.create(
                user=request.user,
                name=user_name,
                age=0,  # Default age, user can update if needed
                blood_group=blood_group,
                allergies=allergies,
                chronic_conditions=chronic_conditions,
                medications=medications,
            )
            action = 'created'
            is_new_user = True
            
            # Generate QR code for new user
            qr_url = request.build_absolute_uri(f'/qr/{user_profile.qr_token}/')
            qr_image = generate_qr_code(user_profile.qr_token, qr_url)
            user_profile.qr_image = qr_image
            user_profile.save()
        
        # Update profile fields
        user_profile.blood_group = blood_group
        user_profile.allergies = allergies
        user_profile.chronic_conditions = chronic_conditions
        user_profile.medications = medications
        user_profile.save()
        
        context = {
            'user_profile': user_profile,
            'is_new_user': is_new_user,
            'action': action,
            'qr_token': user_profile.qr_token,
            'allergies_list': [item.strip() for item in user_profile.allergies.split(',') if item.strip()] if user_profile.allergies else [],
            'conditions_list': [item.strip() for item in user_profile.chronic_conditions.split(',') if item.strip()] if user_profile.chronic_conditions else [],
            'medications_list': [item.strip() for item in user_profile.medications.split(',') if item.strip()] if user_profile.medications else [],
        }
        return render(request, 'hospital/report_result.html', context)


# ==========================================
# LOG HOSPITAL VISIT (AJAX)
# ==========================================
@require_http_methods(["POST"])
def log_hospital_visit(request):
    """
    AJAX endpoint to log a hospital visit for a patient.
    Records visit history with timestamp.
    """
    try:
        qr_token = request.POST.get('qr_token')
        hospital_id = request.POST.get('hospital_id')
        treatment_id = request.POST.get('treatment_id')
        doctor_name = request.POST.get('doctor_name', '')
        purpose = request.POST.get('purpose', '')
        notes = request.POST.get('notes', '')
        
        # Get user profile and hospital
        user_profile = get_object_or_404(UserProfile, qr_token=qr_token)
        hospital = get_object_or_404(Hospital, id=hospital_id)
        treatment = None
        if treatment_id:
            treatment = Treatment.objects.filter(id=treatment_id).first()
        
        # Log the visit
        visit = HospitalVisit.objects.create(
            user_profile=user_profile,
            hospital=hospital,
            treatment=treatment,
            doctor_name=doctor_name,
            purpose=purpose,
            notes=notes,
        )
        
        return JsonResponse({
            'success': True,
            'message': f'Visit logged for {hospital.name}',
            'visit_id': visit.id,
            'visit_date': visit.visit_date.strftime('%Y-%m-%d %H:%M'),
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e),
        }, status=400)


# ==========================================
# AI HOSPITAL RECOMMENDATION ENGINE
# ==========================================
@login_required(login_url='hospital:root_login')
def recommend(request):
    """
    Recommend hospitals and doctors based on:
    - condition (treatment name keyword)
    - budget (max avg cost)
    - city (used as proxy for distance)

    Returns best hospital (by rating), cheapest option, closest (same city),
    and best doctor match (specialization contains condition).
    """
    results = {}
    query = ''
    budget = None
    city = ''

    if request.method == 'POST':
        query = request.POST.get('condition', '').strip()
        budget_raw = request.POST.get('budget', '').strip()
        city = request.POST.get('city', '').strip()

        try:
            budget = int(budget_raw) if budget_raw else None
        except ValueError:
            budget = None

        # Find treatment that best matches the condition
        treatment = None
        if query:
            treatment = Treatment.objects.filter(name__icontains=query).first()

        if not treatment:
            # try fuzzy by words
            treatment = Treatment.objects.filter(name__icontains=query.split()[0]).first() if query else None

        if treatment:
            costs = HospitalTreatmentCost.objects.filter(treatment=treatment).select_related('hospital')

            # Build list of (hospital, avg_cost)
            hospital_infos = []
            for c in costs:
                hospital_infos.append({
                    'hospital': c.hospital,
                    'avg_cost': c.average_cost(),
                    'min_cost': c.min_cost,
                    'max_cost': c.max_cost,
                })

            # Best hospital by rating among those that provide the treatment
            best_hospital = None
            if hospital_infos:
                best_hospital = max(hospital_infos, key=lambda x: x['hospital'].rating)

            # Cheapest option by avg_cost
            cheapest = None
            if hospital_infos:
                cheapest = min(hospital_infos, key=lambda x: x['avg_cost'])

            # Closest: prefer same city if provided
            closest = None
            if city:
                same_city = [h for h in hospital_infos if city.lower() in (h['hospital'].city or '').lower()]
                if same_city:
                    # choose highest rated within same city
                    closest = max(same_city, key=lambda x: x['hospital'].rating)
            if not closest and hospital_infos:
                # fallback to best_hospital
                closest = best_hospital

            # Best doctor match: match specialization to condition
            best_doctor = None
            if query:
                matched_doctors = Doctor.objects.filter(specialization__icontains=query).select_related('hospital')
                if matched_doctors.exists():
                    # rank by rating then experience
                    best_doctor = matched_doctors.order_by('-rating', '-experience').first()
                else:
                    # try partial keyword
                    first_word = query.split()[0] if query.split() else ''
                    if first_word:
                        matched_doctors = Doctor.objects.filter(specialization__icontains=first_word)
                        if matched_doctors.exists():
                            best_doctor = matched_doctors.order_by('-rating', '-experience').first()

            # Budget filtering
            affordable = None
            if budget is not None and hospital_infos:
                affordable_list = [h for h in hospital_infos if h['avg_cost'] <= budget]
                if affordable_list:
                    # choose best rated among affordable
                    affordable = max(affordable_list, key=lambda x: x['hospital'].rating)

            results = {
                'treatment': treatment,
                'best_hospital': best_hospital,
                'cheapest': cheapest,
                'closest': closest,
                'best_doctor': best_doctor,
                'affordable': affordable,
                'hospital_infos': hospital_infos,
            }
        else:
            results = {'error': 'No matching treatment found for your condition.'}

    context = {
        'query': query,
        'budget': budget,
        'city': city,
        'results': results,
        'treatments': Treatment.objects.all()[:20],
    }
    return render(request, 'hospital/recommend.html', context)

