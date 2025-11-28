# 📖 MediCompare+ Quick Reference

## Getting Started (5 minutes)

### Windows
```bash
setup.bat
python manage.py runserver
```

### macOS/Linux
```bash
bash setup.sh
python manage.py runserver
```

Then visit: **http://localhost:8000**

## Common Commands

### Database
```bash
python manage.py migrate              # Apply migrations
python manage.py makemigrations       # Create migrations
python manage.py seed_data            # Populate with fake data
```

### Server
```bash
python manage.py runserver            # Start dev server
python manage.py runserver 8001       # Use different port
```

### Admin
```bash
python manage.py createsuperuser      # Create admin user
python manage.py changepassword user  # Change password
```

### Utilities
```bash
python manage.py shell                # Django shell
python manage.py help                 # Show all commands
```

## Project Structure Quick Map

```
📁 medico_compare/
├── 📄 manage.py              ← Main command file
├── 📄 requirements.txt       ← Dependencies
├── 📄 db.sqlite3            ← Database
│
├── 📁 medico_compare/       ← Project config
│   ├── settings.py          ← App settings
│   ├── urls.py              ← Project URLs
│   └── wsgi.py
│
├── 📁 hospital/             ← Main app
│   ├── models.py            ← Database models
│   ├── views.py             ← View logic
│   ├── urls.py              ← App URLs
│   ├── admin.py             ← Admin panel
│   ├── utils.py             ← QR generation
│   │
│   ├── 📁 templates/hospital/
│   │   ├── base.html        ← Base template
│   │   ├── home.html        ← Home page
│   │   ├── results.html     ← Search results
│   │   ├── compare.html     ← Comparison page
│   │   ├── hospital_detail.html
│   │   └── qr_display.html
│   │
│   ├── 📁 static/hospital/css/
│   │   └── apple.css        ← Main stylesheet
│   │
│   └── 📁 management/commands/
│       └── seed_data.py     ← Database seeding
│
└── 📁 media/qr/            ← QR images
```

## File Purposes

| File | Purpose |
|------|---------|
| `models.py` | Database schema definitions |
| `views.py` | Business logic and request handling |
| `urls.py` | URL routing configuration |
| `admin.py` | Django admin interface setup |
| `utils.py` | Utility functions (QR generation) |
| `apple.css` | UI styling (Apple theme) |
| `base.html` | Base template with navigation |
| `settings.py` | Django configuration |
| `seed_data.py` | Populate database with fake data |

## URL Reference

| URL | Purpose | View |
|-----|---------|------|
| `/` | Home page | `home()` |
| `/search/?treatment=X` | Search results | `search_results()` |
| `/hospital/<id>/` | Hospital details | `hospital_detail()` |
| `/compare/` | Compare hospitals | `compare_hospitals()` |
| `/qr/<token>/` | QR profile view | `qr_profile_detail()` |
| `/api/add-comparison/` | Add to compare (AJAX) | `add_to_comparison()` |
| `/api/get-comparison/` | Get compare list (AJAX) | `get_comparison_list()` |
| `/admin/` | Admin panel | Django admin |

## Model Relationships

```
Hospital (1) ──→ (Many) HospitalTreatmentCost
             ──→ (Many) Doctor
             
Treatment (1) ──→ (Many) HospitalTreatmentCost

UserProfile (1) ──→ (1) QR Code
```

## Data Model Fields

### Hospital
- `name`, `city`, `address`, `phone`
- `rating` (0-5.0)
- `is_government`, `insurance_supported`
- `emergency_24x7`, `icu_available`, `nicu_available`

### Treatment
- `name`

### HospitalTreatmentCost
- `hospital_id`, `treatment_id`
- `min_cost`, `max_cost`

### Doctor
- `hospital_id`, `name`, `specialization`
- `experience` (years), `rating` (0-5.0)

### UserProfile
- `name`, `age`, `blood_group`
- `allergies`, `chronic_conditions`, `medications`
- `qr_token` (unique), `qr_image`

## Seeded Data

After running `seed_data`, you get:
- **10 Hospitals** in Bangalore
- **8 Treatments** (C-section, Angioplasty, etc.)
- **15 Doctors** with specializations
- **2 User Profiles** with medical info

## Filter & Sort Options

### Filters
- Government hospital: `?government=on`
- Insurance support: `?insurance=on`
- ICU available: `?icu=on`
- 24/7 emergency: `?emergency=on`

### Sort
- By rating: `?sort=rating`
- Low to high cost: `?sort=low_cost`
- High to low cost: `?sort=high_cost`

## Common Code Patterns

### Get Hospital with Related Data
```python
hospital = Hospital.objects.prefetch_related(
    'doctors', 'treatment_costs'
).get(id=hospital_id)
```

### Filter Hospitals by Criteria
```python
hospitals = Hospital.objects.filter(
    is_government=False,
    insurance_supported=True,
    emergency_24x7=True
)
```

### Calculate Averages
```python
from django.db.models import Avg
avg_rating = Doctor.objects.filter(
    hospital_id=hospital_id
).aggregate(Avg('rating'))['rating__avg']
```

### Generate QR Code
```python
from hospital.utils import generate_qr_code
qr_url = f'http://localhost:8000/qr/{token}/'
user_profile.qr_image = generate_qr_code(token, qr_url)
user_profile.save()
```

## CSS Classes Quick Reference

### Layout
- `.card` - White card with shadow
- `.container` - Max-width 1200px
- `.grid` - CSS Grid layout
- `.section` - Major section with margin

### Components
- `.btn` - Button base
- `.btn-primary`, `.btn-secondary`, `.btn-success`
- `.badge`, `.tag` - Labels
- `.alert` - Alert boxes
- `.rating` - Star ratings

### Cards
- `.hospital-card` - Hospital listing
- `.doctor-item` - Doctor profile
- `.profile-field` - Profile display

### Responsive Breakpoints
- Desktop: Full width
- Tablet (768px): 2 columns
- Mobile (480px): 1 column

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Port 8000 in use | `python manage.py runserver 8001` |
| Database error | `python manage.py migrate` |
| Static files missing | `python manage.py collectstatic` |
| QR not generating | `pip install --upgrade Pillow` |
| Template not found | Check `INSTALLED_APPS` and template paths |
| CSS not loading | Check `STATIC_ROOT` and `STATIC_URL` |

## Performance Tips

1. **Use `select_related()`** for Foreign Keys
2. **Use `prefetch_related()`** for Reverse Relations
3. **Filter Early** in QuerySet
4. **Use `.only()` or `.defer()`** for large models
5. **Index Frequently Queried Fields**

## Security Notes

⚠️ **Before Production:**
- [ ] Set `DEBUG = False`
- [ ] Change `SECRET_KEY`
- [ ] Update `ALLOWED_HOSTS`
- [ ] Use environment variables for secrets
- [ ] Enable HTTPS/SSL
- [ ] Set secure cookies

## Testing Workflow

1. **Search Test**: Home → Search → Filter → Compare
2. **Detail Test**: Click hospital → View details → Check all info
3. **QR Test**: Create profile → Generate QR → Scan → View
4. **Responsive**: Resize browser → Check mobile view
5. **Admin Test**: Create/Edit/Delete items in `/admin/`

## Useful Django Features Used

✅ Models with ForeignKey and choices
✅ Django ORM queries and aggregations
✅ Model methods (average_cost, __str__)
✅ Django admin with custom display
✅ Session management for comparison
✅ AJAX with CSRF protection
✅ Template inheritance
✅ Management commands
✅ Static files and media handling

## Next Steps

After setup, try:

1. **Search** for treatments
2. **View** hospital details
3. **Compare** hospitals
4. **Create** user profile in admin
5. **Generate** QR code
6. **Scan** QR to view profile
7. **Explore** responsive design
8. **Customize** CSS or features

## Resources

- [MediCompare+ README](README.md) - Full documentation
- [Development Guide](DEVELOPMENT.md) - In-depth guide
- [Django Docs](https://docs.djangoproject.com/)
- [Django ORM](https://docs.djangoproject.com/en/4.2/topics/db/)

---

**Happy coding!** 🏥✨

For questions or issues, refer to the full documentation in README.md
