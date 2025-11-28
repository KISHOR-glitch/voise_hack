# 🚀 MediCompare+ Development Guide

## Project Overview

MediCompare+ is a Django-based hospital comparison platform with an Apple-inspired UI. It enables users to search, compare, and analyze hospital treatment costs with detailed doctor profiles and QR-based medical profiles.

## Technology Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **QR Generation**: python-qrcode 7.4.2
- **Image Processing**: Pillow 10.1.0
- **Server**: Daphne (ASGI)

## Project Architecture

### Models (hospital/models.py)

```
Hospital
├── name, city, address, phone
├── rating (0-5)
└── Facilities: ICU, NICU, Emergency, Insurance

Treatment
└── name, description

HospitalTreatmentCost
├── hospital (FK)
├── treatment (FK)
└── min_cost, max_cost

Doctor
├── hospital (FK)
├── name, specialization
├── experience, rating

UserProfile
├── name, age, blood_group
├── allergies, chronic_conditions, medications
└── qr_token, qr_image
```

### Views (hospital/views.py)

1. **home()** - Homepage with search and featured content
2. **search_results()** - Treatment search with filters
3. **hospital_detail()** - Full hospital information
4. **compare_hospitals()** - Side-by-side comparison
5. **qr_profile_detail()** - Medical profile from QR
6. **generate_qr_profile()** - Generate QR code
7. **add_to_comparison()** - AJAX comparison add
8. **remove_from_comparison()** - AJAX comparison remove
9. **get_comparison_list()** - AJAX get current comparison

### URL Routes (hospital/urls.py)

```
/                           → home
/search/                    → search_results
/hospital/<id>/             → hospital_detail
/compare/                   → compare_hospitals
/qr/<token>/                → qr_profile_detail
/qr/generate/<id>/          → generate_qr_profile
/api/add-comparison/        → add_to_comparison (AJAX)
/api/remove-comparison/     → remove_from_comparison (AJAX)
/api/get-comparison/        → get_comparison_list (AJAX)
```

## Key Features Implementation

### 1. Treatment Search with Filters

**File**: `hospital/views.py` - `search_results()`

Features:
- Search by treatment name (case-insensitive)
- Filter by hospital type (government/private)
- Filter by insurance support
- Filter by facilities (ICU, 24/7 emergency)
- Sort by rating, low cost, or high cost
- Display cost ranges, doctor info, facilities

### 2. Hospital Comparison

**File**: `hospital/views.py` - `compare_hospitals()`

Features:
- Compare 2-3 hospitals side-by-side
- Comparison table with key metrics
- Average doctor experience calculation
- Average doctor ratings
- Facility comparison
- Links to full details

### 3. QR Medical Profile

**File**: `hospital/utils.py` - `generate_qr_code()`

Features:
- Generate QR code for medical profile
- Store QR image in media/qr/
- Display profile at /qr/<token>/
- Auto-suggest hospitals based on conditions
- Parse allergies, medications, conditions

### 4. Session-Based Comparison

**File**: `hospital/views.py` - AJAX functions

Features:
- Store selected hospitals in Django session
- AJAX add/remove/get comparison
- Persistent across page refreshes
- Support for 2-3 hospital comparison

## Development Workflow

### Adding a New Feature

1. **Update Models** (if needed)
   ```python
   # hospital/models.py
   class NewModel(models.Model):
       # Add fields
       pass
   ```

2. **Create Migration**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Add View Logic**
   ```python
   # hospital/views.py
   def new_feature(request):
       # Logic here
       return render(request, 'hospital/template.html', context)
   ```

4. **Add URL Route**
   ```python
   # hospital/urls.py
   path('feature/', views.new_feature, name='feature'),
   ```

5. **Create Template**
   ```html
   <!-- hospital/templates/hospital/template.html -->
   {% extends 'hospital/base.html' %}
   {% block content %}
   <!-- Template here -->
   {% endblock %}
   ```

6. **Test Locally**
   ```bash
   python manage.py runserver
   ```

### Database Queries

Use Django ORM exclusively (no raw SQL):

```python
# Get all hospitals with rating >= 4
hospitals = Hospital.objects.filter(rating__gte=4.0)

# Get treatment costs for a hospital
costs = HospitalTreatmentCost.objects.filter(
    hospital_id=hospital_id
).select_related('treatment')

# Get average doctor experience
from django.db.models import Avg
avg_exp = Doctor.objects.filter(
    hospital_id=hospital_id
).aggregate(Avg('experience'))['experience__avg']
```

### QR Code Generation

```python
from hospital.utils import generate_qr_code

# Generate QR for a profile
qr_url = request.build_absolute_uri(f'/qr/{token}/')
user_profile.qr_image = generate_qr_code(token, qr_url)
user_profile.save()
```

### AJAX Implementation

```javascript
// Fetch API example
fetch('/api/add-comparison/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
        'X-CSRFToken': getCookie('csrftoken')
    },
    body: 'hospital_id=' + hospitalId
})
.then(response => response.json())
.then(data => console.log(data));
```

## CSS Architecture

**File**: `hospital/static/hospital/css/apple.css`

CSS Organization:
- CSS Variables for colors and spacing
- Global styles and typography
- Component styles (cards, buttons, forms)
- Layout utilities (grid, flexbox)
- Responsive breakpoints (768px, 480px)

Key Classes:
- `.card` - Apple-style card component
- `.btn`, `.btn-primary`, `.btn-secondary` - Button variants
- `.badge` - Small labels
- `.rating` - Star rating display
- `.hospital-card` - Hospital listing card
- `.comparison-table` - Comparison data table
- `.qr-container` - QR profile layout

## Testing

### Manual Testing Checklist

- [ ] Search page filters work correctly
- [ ] Comparison adds/removes hospitals properly
- [ ] Hospital detail page displays all info
- [ ] QR code generates and displays correctly
- [ ] QR profile shows medical information
- [ ] Responsive design works on mobile
- [ ] All links navigate correctly
- [ ] Admin panel works for CRUD

### Common Test Scenarios

1. **Search Test**
   ```
   1. Go to home
   2. Search for "Angioplasty"
   3. Verify results show hospitals offering this
   4. Apply filters and verify they work
   ```

2. **Comparison Test**
   ```
   1. Search for a treatment
   2. Add 2-3 hospitals to comparison
   3. Go to compare page
   4. Verify table shows all hospitals
   5. Remove a hospital and verify update
   ```

3. **QR Test**
   ```
   1. Go to admin panel
   2. Create a UserProfile
   3. Visit /qr/generate/<id>/
   4. Verify QR code is generated
   5. Copy QR URL and scan/visit
   6. Verify profile displays
   ```

## Performance Tips

### Database Optimization

1. **Use select_related() for Foreign Keys**
   ```python
   costs = HospitalTreatmentCost.objects.select_related(
       'hospital', 'treatment'
   ).all()
   ```

2. **Use prefetch_related() for Reverse Relations**
   ```python
   hospitals = Hospital.objects.prefetch_related(
       'doctors', 'treatment_costs'
   ).all()
   ```

3. **Filter Early**
   ```python
   # Good
   costs = costs.filter(min_cost__lte=100000)
   
   # Avoid
   all_costs = HospitalTreatmentCost.objects.all()
   filtered = [c for c in all_costs if c.min_cost <= 100000]
   ```

### Frontend Optimization

1. **Lazy Load Images**
   ```html
   <img src="..." loading="lazy" />
   ```

2. **Minimize CSS/JS**
   - apple.css is already organized
   - Combine scripts when possible

3. **Cache Static Files**
   ```bash
   python manage.py collectstatic
   ```

## Debugging

### Django Debug Toolbar (Optional)

```bash
pip install django-debug-toolbar
```

Add to INSTALLED_APPS:
```python
INSTALLED_APPS += ['debug_toolbar']
```

Add to MIDDLEWARE:
```python
MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']
```

### Common Issues

**Issue**: Migrations not found
```bash
python manage.py makemigrations hospital
python manage.py migrate
```

**Issue**: Static files not loading
```bash
python manage.py collectstatic --clear --noinput
```

**Issue**: Port already in use
```bash
python manage.py runserver 8001
```

**Issue**: QR code not generating
```bash
pip install --upgrade Pillow
```

## Deployment Checklist

- [ ] Set DEBUG=False in settings.py
- [ ] Change SECRET_KEY to a secure value
- [ ] Update ALLOWED_HOSTS
- [ ] Configure STATIC_ROOT and MEDIA_ROOT
- [ ] Set up database backups
- [ ] Enable HTTPS/SSL
- [ ] Configure email settings
- [ ] Set up logging
- [ ] Test all features in production-like environment
- [ ] Set up monitoring and alerts

## File Organization Best Practices

```
hospital/
├── models.py          # Single file - all models
├── views.py           # Single file - all views
├── urls.py            # Single file - all routes
├── utils.py           # Helper functions
├── admin.py           # Admin configuration
├── apps.py            # App configuration
└── management/
    └── commands/
        └── seed_data.py  # Data population
```

## Contributing Guidelines

1. Follow PEP 8 style guide
2. Add docstrings to functions
3. Write descriptive commit messages
4. Test changes locally
5. Update README if adding features
6. Comment complex logic
7. Keep functions focused and small

## Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django ORM Guide](https://docs.djangoproject.com/en/4.2/topics/db/models/)
- [Django Templates](https://docs.djangoproject.com/en/4.2/topics/templates/)
- [QR Code Library](https://github.com/lincolnloop/python-qrcode)
- [Pillow Documentation](https://pillow.readthedocs.io/)

---

Happy developing! 🚀
