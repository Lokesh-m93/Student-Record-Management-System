from django.urls import path
from . import views

urlpatterns = [
    # Landing & Auth
    path('', views.landing_view, name='landing'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),

    # Student Records
    path('students/', views.student_list_view, name='student_list'),
    path('students/add/', views.student_create_view, name='student_create'),
    path('students/<int:pk>/', views.student_detail_view, name='student_detail'),
    path('students/<int:pk>/edit/', views.student_edit_view, name='student_edit'),
    path('students/<int:pk>/delete/', views.student_delete_view, name='student_delete'),
    path('students/<int:pk>/id-card/', views.student_id_card_view, name='student_id_card'),
    path('students/export/csv/', views.export_students_csv, name='export_students_csv'),

    # Fees Management
    path('fees/', views.fees_list_view, name='fees_list'),
    path('fees/add/', views.fee_create_view, name='fee_create'),
    path('fees/<int:pk>/pay/', views.fee_pay_view, name='fee_pay'),
    path('fees/<int:pk>/receipt/', views.fee_receipt_view, name='fee_receipt'),

    # Class & Academics
    path('classes/', views.classroom_list_view, name='classroom_list'),
    path('classes/add/', views.classroom_create_view, name='classroom_create'),
    path('classes/<int:pk>/', views.classroom_detail_view, name='classroom_detail'),
]
