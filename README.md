# 🏥 MediCompare+ - Hospital Cost Comparison Platform

A modern Django web application for comparing hospital treatment costs with an Apple-style UI theme. Built with Django, SQLite3, and featuring QR medical profiles.

## ✨ Features

### 1. **Hospital Treatment Cost Comparison System**
- 🔍 Search treatments across multiple hospitals
- 💰 View detailed cost breakdowns
- ⭐ Hospital ratings and reviews
- 🏥 Filter by facilities (ICU, NICU, Emergency)
- 💳 Filter by insurance support
- 🏛️ Government vs Private hospital filters
- 📊 Side-by-side hospital comparison
- 👨‍⚕️ Doctor profiles and specializations

### 2. **QR Medical Profile System**
- 📱 Generate QR codes for medical profiles
- 🩺 Store medical information securely
- ⚕️ Auto-suggest hospitals based on conditions
- 🚨 Emergency medical information access

### 3. **Apple-Style UI**
- 🎨 Clean, minimal white layout
- 🌫️ Soft shadows and blur effects
- 🎯 Rounded cards and buttons
- 📱 Fully responsive design
- ⚡ Smooth animations and transitions

## 📋 Project Structure

```
medico_compare/
├── medico_compare/              # Project configuration
│   ├── __init__.py
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Project URLs
│   ├── wsgi.py
│   └── asgi.py
├── hospital/                    # Main app
│   ├── models.py               # Database models
│   ├── views.py                # View logic
│   ├── urls.py                 # App URLs
│   ├── utils.py                # QR generation utility
│   ├── admin.py                # Django admin
│   ├── templates/hospital/     # HTML templates
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── results.html
│   │   ├── compare.html
│   │   ├── hospital_detail.html
│   │   └── qr_display.html
│   ├── static/hospital/
│   │   └── css/
│   │       └── apple.css       # Apple-style theme
│   └── management/commands/
│       └── seed_data.py        # Populate database
├── media/
│   └── qr/                     # QR code images
├── manage.py
├── requirements.txt
└── db.sqlite3                  # SQLite database
```

## 🗄️ Database Models

### Hospital
- name, city, address, phone
- rating, is_government, insurance_supported
- emergency_24x7, icu_available, nicu_available

### Treatment
- name, description

### HospitalTreatmentCost
- hospital (FK), treatment (FK)
- min_cost, max_cost

### Doctor
- hospital (FK), name, specialization
- experience, rating

### UserProfile
- name, age, blood_group
- allergies, chronic_conditions, medications
- qr_token, qr_image

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip
- Virtual Environment (recommended)

### Installation

1. **Clone/Create the project**
   ```bash
   cd medico_compare
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Seed the database with fake data**
   ```bash
   python manage.py seed_data
   ```

6. **Create a superuser (optional, for admin panel)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Home: http://localhost:8000
   - Admin Panel: http://localhost:8000/admin (if superuser created)

## 📊 Seeded Data

The `seed_data` management command populates:

- **10 Hospitals** in Bangalore with realistic details
- **8 Treatments**: C-section, Angioplasty, Appendix surgery, Gallbladder removal, Knee replacement, Kidney stone removal, Bypass surgery, Dialysis
- **15 Doctors** with specializations and experience
- **Realistic cost ranges** for each hospital-treatment combination
- **2 User profiles** with medical information for QR testing

## 🎨 UI Features

### Pages

1. **Home Page (`/`)**
   - Hero section with app description
   - Search bar for treatments
   - Popular treatments grid
   - Top-rated hospitals
   - How it works section
   - Key features overview

2. **Search Results (`/search/`)**
   - Treatment search results
   - Hospital listings with costs
   - Sidebar filters:
     - Sort by rating/cost
     - Filter by hospital type
     - Filter by insurance support
     - Filter by facilities
   - Add to comparison button

3. **Hospital Detail (`/hospital/<id>/`)**
   - Complete hospital information
   - Treatment costs breakdown
   - Doctor profiles and ratings
   - Facilities checklist
   - Map placeholder
   - Comparison button

4. **Compare Hospitals (`/compare/`)**
   - Side-by-side comparison table
   - Key metrics comparison
   - Average doctor experience
   - Facilities comparison
   - Links to full details

5. **QR Medical Profile (`/qr/<token>/`)**
   - Display medical profile
   - QR code image
   - Personal information
   - Allergies and conditions
   - Current medications
   - Hospital recommendations based on health conditions

### CSS Theme

**Apple-inspired design with:**
- Soft shadows: `0 1px 3px rgba(0, 0, 0, 0.08)`
- Rounded corners: 6-16px border-radius
- Clean typography: -apple-system font stack
- Color palette:
  - Primary: #007AFF (Blue)
  - Success: #34C759 (Green)
  - Warning: #FF9500 (Orange)
  - Danger: #FF3B30 (Red)
  - Backgrounds: #ffffff, #f5f5f7
  - Text: #1d1d1f

## 🔗 URL Routing

```
/                              # Home page
/search/?treatment=...         # Search results
/hospital/<id>/                # Hospital details
/compare/                       # Hospital comparison
/qr/<token>/                   # QR profile view
/qr/generate/<id>/             # Generate QR code
/api/add-comparison/           # Add to comparison (AJAX)
/api/remove-comparison/        # Remove from comparison (AJAX)
/api/get-comparison/           # Get comparison list (AJAX)
/admin/                        # Django admin panel
```

## 🎯 Usage Examples

### Search for a Treatment
1. Go to http://localhost:8000
2. Enter a treatment name (e.g., "Angioplasty")
3. View hospitals offering that treatment
4. Filter by cost, insurance, facilities

### Compare Hospitals
1. From search results, click "Compare" on hospitals
2. Go to `/compare/` to view comparison
3. See side-by-side metrics and costs

### View Hospital Details
1. Click "View Details" on any hospital
2. See treatment costs, doctor profiles
3. View facilities and emergency services

### Generate QR Medical Profile
1. Admin panel: Add a UserProfile
2. Visit `/qr/generate/<profile_id>/`
3. QR code is generated and displayed
4. Scan to view medical information at `/qr/<token>/`

## 🛠️ API Endpoints

### Add Hospital to Comparison
- **POST** `/api/add-comparison/`
- Body: `hospital_id=<id>`
- Returns: JSON with count and message

### Remove Hospital from Comparison
- **POST** `/api/remove-comparison/`
- Body: `hospital_id=<id>`
- Returns: JSON with count and message

### Get Comparison List
- **GET** `/api/get-comparison/`
- Returns: JSON with hospital data and count

## 🔐 Security Notes

- Change `SECRET_KEY` in `settings.py` for production
- Set `DEBUG = False` for production
- Use environment variables for sensitive data
- Implement proper authentication for user profiles
- Add HTTPS/SSL for production

## 📱 Browser Support

- Chrome/Chromium 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- Mobile browsers (iOS Safari, Chrome Android)

## 🐛 Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Errors
```bash
python manage.py migrate --run-syncdb
```

### Static Files Not Loading
```bash
python manage.py collectstatic --noinput
```

### QR Code Generation Issues
Ensure Pillow is installed:
```bash
pip install --upgrade Pillow
```

## 📈 Future Enhancements

- [ ] User authentication and profiles
- [ ] Booking appointments
- [ ] Real payment integration
- [ ] Email notifications
- [ ] SMS alerts
- [ ] Insurance provider integration
- [ ] Google Maps integration
- [ ] Real-time availability
- [ ] Reviews and ratings system
- [ ] Multi-language support

## 🤝 Contributing

Feel free to fork, modify, and improve this project!

## 📄 License

MIT License - Open source project

## 👨‍💻 Author

Built with ❤️ for healthcare transparency

---

**Questions or Issues?** Create an issue or check the documentation.

Happy Hospital Comparing! 🏥✨
