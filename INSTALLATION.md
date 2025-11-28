# ✅ MediCompare+ Installation & Verification Guide

## 📋 Pre-Installation Checklist

- [ ] Python 3.8+ installed (`python --version`)
- [ ] pip package manager available (`pip --version`)
- [ ] Git installed (optional, for version control)
- [ ] 500MB disk space available
- [ ] Internet connection (for package downloads)

---

## 🚀 Installation Steps

### Option 1: Automated Setup (Recommended)

#### Windows Users
```bash
cd medico_compare
setup.bat
```

#### macOS/Linux Users
```bash
cd medico_compare
bash setup.sh
chmod +x setup.sh  # If needed
```

**Expected Output:**
```
========================================
  MediCompare+ - Quick Start Setup
========================================

[1/5] Creating virtual environment...
[2/5] Activating virtual environment...
[3/5] Installing dependencies...
[4/5] Running migrations...
[5/5] Seeding database with fake data...

========================================
  Setup Complete!
========================================
```

### Option 2: Manual Setup (All Platforms)

#### Step 1: Create Virtual Environment
```bash
python -m venv venv
```

#### Step 2: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Expected:** Your terminal shows `(venv)` prefix

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Expected Output:**
```
Successfully installed Django-4.2.7 Pillow-10.1.0 qrcode-7.4.2 daphne-4.0.0 python-dotenv-1.0.0
```

#### Step 4: Apply Database Migrations
```bash
python manage.py migrate
```

**Expected Output:**
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, hospital, sessions

Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
  Applying hospital.0001_initial... OK
```

#### Step 5: Seed Database with Test Data
```bash
python manage.py seed_data
```

**Expected Output:**
```
Starting database seed...
Creating treatments...
  ✓ Created treatment: C-section
  ✓ Created treatment: Angioplasty
  ...

Creating hospitals...
  ✓ Created hospital: Apollo Hospital
  ✓ Created hospital: Fortis Hospital
  ...

Summary:
  • Treatments: 8
  • Hospitals: 10
  • Hospital-Treatment Mappings: 52
  • Doctors: 15
  • User Profiles: 2

✅ Database seeding completed successfully!
```

---

## 🧪 Verification Steps

### Step 1: Verify Installation
```bash
# Check Python
python --version
# Expected: Python 3.8+ 

# Check Django
python -c "import django; print(django.get_version())"
# Expected: 4.2.7

# Check installed packages
pip list
# Expected: Django, Pillow, qrcode, daphne, python-dotenv
```

### Step 2: Verify Database
```bash
python manage.py shell
```

Then in the shell:
```python
from hospital.models import Hospital, Treatment, Doctor, UserProfile

# Check hospitals
print(f"Hospitals: {Hospital.objects.count()}")
# Expected: 10

# Check treatments
print(f"Treatments: {Treatment.objects.count()}")
# Expected: 8

# Check doctors
print(f"Doctors: {Doctor.objects.count()}")
# Expected: 15

# Check profiles
print(f"User Profiles: {UserProfile.objects.count()}")
# Expected: 2

# List sample hospital
hospital = Hospital.objects.first()
print(f"Hospital: {hospital.name} - {hospital.city}")
# Expected: Hospital name and city

# Exit shell
exit()
```

### Step 3: Start Development Server
```bash
python manage.py runserver
```

**Expected Output:**
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
March 28, 2025 - 14:30:00
Django version 4.2.7, using settings 'medico_compare.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Step 4: Test the Application

Open your browser and navigate to:

#### 🏠 Home Page
```
http://localhost:8000/
```

**Verify:**
- [ ] Page loads without errors
- [ ] MediCompare+ logo visible
- [ ] Search bar present
- [ ] Featured treatments displayed
- [ ] Top hospitals shown
- [ ] Navigation menu visible

#### 🔍 Search Page
```
http://localhost:8000/search/?treatment=Angioplasty
```

**Verify:**
- [ ] Results displayed for Angioplasty
- [ ] Hospital listings visible
- [ ] Cost ranges shown
- [ ] Filter sidebar present
- [ ] Sort dropdown works
- [ ] Hospitals have ratings

#### 🏥 Hospital Detail
```
http://localhost:8000/hospital/1/
```

**Verify:**
- [ ] Hospital name displayed
- [ ] All treatments and costs shown
- [ ] Doctors list visible
- [ ] Facilities checklist present
- [ ] Contact information shown
- [ ] Action buttons present

#### ⚖️ Compare Page
```
http://localhost:8000/compare/
```

**Verify:**
- [ ] Page loads (even if empty)
- [ ] Message shown if no hospitals selected
- [ ] Comparison table structure visible

#### 📱 QR Profile
```
http://localhost:8000/qr/
```

Will need a valid token (from UserProfile in database)

#### 🛠️ Admin Panel
```
http://localhost:8000/admin/
```

**Verify:**
- [ ] Admin login page loads
- [ ] Can access hospital list
- [ ] Can see treatments
- [ ] Doctor management visible
- [ ] User profiles listed

---

## ✅ Functional Testing Checklist

### Search Functionality
- [ ] Search for "C-section" shows results
- [ ] Search for "Angioplasty" shows results
- [ ] Search is case-insensitive
- [ ] Empty search shows message
- [ ] Search button works

### Filtering
- [ ] "Government" filter works
- [ ] "Insurance" filter works
- [ ] "ICU" filter works
- [ ] "24/7 Emergency" filter works
- [ ] Multiple filters combine correctly
- [ ] Filter text shows applied filters

### Sorting
- [ ] "Highest Rating" sorts correctly
- [ ] "Lowest Cost" sorts correctly
- [ ] Sort changes results immediately

### Hospital Details
- [ ] Doctor list displays
- [ ] Treatment costs show min/max
- [ ] Average cost calculated correctly
- [ ] Facilities display with icons
- [ ] Phone number shows
- [ ] Rating displays

### Comparison
- [ ] "Add to Compare" adds hospital
- [ ] Session stores hospitals
- [ ] Comparison page shows table
- [ ] Table displays all metrics
- [ ] Remove comparison works
- [ ] Count updates correctly

### Responsive Design
- [ ] Desktop view looks correct
- [ ] Tablet view responsive (resize to 768px)
- [ ] Mobile view responsive (resize to 480px)
- [ ] Buttons touch-friendly on mobile
- [ ] Text readable on all sizes

---

## 🐛 Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution:**
```bash
# Ensure venv is activated
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Reinstall packages
pip install -r requirements.txt
```

### Issue: "Port 8000 already in use"
**Solution:**
```bash
# Use different port
python manage.py runserver 8001
```

### Issue: Database file not found
**Solution:**
```bash
# Recreate database
python manage.py migrate
python manage.py seed_data
```

### Issue: Static files not loading
**Solution:**
```bash
python manage.py collectstatic --clear --noinput
```

### Issue: QR images not displaying
**Solution:**
```bash
# Verify Pillow is installed
pip install --upgrade Pillow

# Check media folder exists
# mkdir media/qr/
```

### Issue: Admin login not working
**Solution:**
```bash
# Create superuser
python manage.py createsuperuser

# Enter username and password
```

---

## 📊 Performance Verification

After opening the application, check:

### Load Time
- [ ] Home page loads in < 2 seconds
- [ ] Search results load in < 1 second
- [ ] Hospital detail loads in < 1 second
- [ ] Comparison page loads in < 1 second

### Functionality Speed
- [ ] Filters respond immediately
- [ ] Sorting changes results instantly
- [ ] Click events respond immediately
- [ ] AJAX calls complete quickly

### Browser Console
- [ ] No JavaScript errors (F12 → Console)
- [ ] No 404 errors in Network tab
- [ ] No CSRF token warnings

---

## 🔐 Security Verification

### Settings Check
```bash
python -c "from django.conf import settings; print(f'DEBUG: {settings.DEBUG}')"
# Expected: True (for development)

python -c "from django.conf import settings; print(f'ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}')"
# Expected: ['*'] or appropriate hosts
```

### CSRF Protection
- [ ] Forms have CSRF token
- [ ] Admin login requires CSRF token
- [ ] POST requests require token

---

## 📈 Data Verification

### Hospital Count
```bash
python manage.py shell
>>> from hospital.models import Hospital
>>> Hospital.objects.count()
10  # Expected
```

### Treatment Distribution
```bash
>>> from hospital.models import Treatment
>>> Treatment.objects.count()
8  # Expected
>>> list(Treatment.objects.values_list('name', flat=True))
['C-section', 'Angioplasty', 'Appendix surgery', ...]
```

### Doctor Assignment
```bash
>>> from hospital.models import Doctor
>>> Doctor.objects.count()
15  # Expected
>>> Doctor.objects.filter(hospital_id=1).count()
# Should be 1-2 per hospital
```

### QR Profiles
```bash
>>> from hospital.models import UserProfile
>>> UserProfile.objects.count()
2  # Expected
>>> profile = UserProfile.objects.first()
>>> print(f"Name: {profile.name}")
>>> print(f"Token: {profile.qr_token}")
```

---

## ✨ Next Steps After Verification

### 1. Explore the Admin Panel
- Create new hospitals
- Add new treatments
- Create user profiles
- Generate QR codes

### 2. Test User Flows
- Complete search → compare → detail journey
- Test all filter combinations
- Test QR profile creation and viewing

### 3. Customize (Optional)
- Modify CSS colors in `apple.css`
- Add hospital logos
- Customize text and messages
- Add real hospital data

### 4. Deployment Preparation
- Read DEVELOPMENT.md for production checklist
- Set up HTTPS/SSL
- Configure database backups
- Set up monitoring

---

## 📞 Support & Help

### If Issues Occur

1. **Check Console Output**
   ```bash
   # Look for error messages in terminal
   ```

2. **Check Django Shell**
   ```bash
   python manage.py shell
   # Test imports and models
   ```

3. **Check Logs**
   ```bash
   # Check for .log files
   ```

4. **Review Documentation**
   - README.md - General guide
   - DEVELOPMENT.md - Technical details
   - QUICK_REFERENCE.md - Quick commands

5. **Verify File Structure**
   ```bash
   # Ensure all files are present
   # Use file explorer or ls command
   ```

---

## ✅ Final Checklist

- [ ] Virtual environment activated
- [ ] All dependencies installed
- [ ] Database migrated successfully
- [ ] Database seeded with data
- [ ] Development server running
- [ ] Home page loads
- [ ] Search works
- [ ] Filters work
- [ ] Hospital details display
- [ ] Comparison works
- [ ] Admin panel accessible
- [ ] No JavaScript console errors
- [ ] Responsive design works
- [ ] All documentation reviewed

---

## 🎉 Installation Complete!

Once all items are verified, you're ready to:

1. **Start Developing** - See DEVELOPMENT.md
2. **Customize** - Modify CSS, templates, features
3. **Deploy** - Follow deployment checklist
4. **Extend** - Add new features as needed

---

## 📝 Additional Notes

### Development Server
- The development server auto-reloads on code changes
- To stop: Press `CTRL+C` in terminal
- To restart: Run `python manage.py runserver` again

### Database
- SQLite3 database stored as `db.sqlite3`
- No database server needed for development
- Perfect for development and testing

### Virtual Environment
- Always activate venv before working
- Each time you open a new terminal, activate it
- Keeps project dependencies isolated

### First Time Setup
- Initial setup takes 2-5 minutes
- Subsequent runs are much faster
- All test data is already seeded

---

**Congratulations! MediCompare+ is now running! 🎉**

For questions, refer to the comprehensive documentation provided.

*Happy exploring and building!*
