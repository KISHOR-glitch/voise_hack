from django.urls import path
from . import views
from . import auth_views

app_name = 'hospital'

urlpatterns = [
    # Main pages
    # Root shows login page first; actual home is under /home/
    path('', auth_views.login_view, name='root_login'),
    path('home/', views.home, name='home'),
    path('search/', views.search_results, name='search_results'),
    
        # Authentication
        path('login/', auth_views.login_view, name='login'),
        path('register/', auth_views.register, name='register'),
        path('logout/', auth_views.logout_view, name='logout'),
        path('dashboard/', auth_views.dashboard, name='dashboard'),
        path('profile-history/', auth_views.profile_history, name='profile_history'),
        path('recommend/', views.recommend, name='recommend'),
    path('hospital/<int:hospital_id>/', views.hospital_detail, name='hospital_detail'),
    path('compare/', views.compare_hospitals, name='compare'),
    
    # QR Profile System
    path('qr/<str:token>/', views.qr_profile_detail, name='qr_profile_detail'),
    path('qr/generate/<int:profile_id>/', views.generate_qr_profile, name='generate_qr_profile'),
    path('upload-report/', views.upload_report, name='upload_report'),
    
    # AJAX APIs
    path('api/add-comparison/', views.add_to_comparison, name='add_to_comparison'),
    path('api/remove-comparison/', views.remove_from_comparison, name='remove_from_comparison'),
    path('api/get-comparison/', views.get_comparison_list, name='get_comparison_list'),
    path('api/log-visit/', views.log_hospital_visit, name='log_hospital_visit'),
]
