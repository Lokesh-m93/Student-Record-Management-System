from django import forms
from django.contrib.auth.models import User
from .models import Student, Classroom, FeeRecord

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'first_name', 'last_name', 'email', 'phone', 'gender', 'date_of_birth',
            'blood_group', 'photo', 'classroom', 'roll_number', 'academic_year', 'status',
            'street_address', 'city', 'state', 'postal_code', 'country',
            'guardian_name', 'guardian_relation', 'guardian_phone', 'guardian_email'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Rahul'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Sharma'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'rahul.sharma@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91 98765 43210'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'blood_group': forms.Select(attrs={'class': 'form-select'}),
            'photo': forms.FileInput(attrs={'class': 'form-control', 'id': 'student_photo_input', 'accept': 'image/*'}),
            'classroom': forms.Select(attrs={'class': 'form-select'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 101'}),
            'academic_year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '2025-2026'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'street_address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Flat/House No., Street Area'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Mumbai / New Delhi'}),
            'state': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Maharashtra'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 400001'}),
            'country': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'India'}),
            'guardian_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Guardian Full Name'}),
            'guardian_relation': forms.Select(attrs={'class': 'form-select'}),
            'guardian_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91 98111 22334'}),
            'guardian_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'guardian@example.com'}),
        }


class FeeRecordForm(forms.ModelForm):
    class Meta:
        model = FeeRecord
        fields = [
            'student', 'fee_type', 'term', 'amount_total', 'amount_paid',
            'due_date', 'payment_method', 'remarks'
        ]
        widgets = {
            'student': forms.Select(attrs={'class': 'form-select'}),
            'fee_type': forms.Select(attrs={'class': 'form-select'}),
            'term': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Term 1 / Semester A'}),
            'amount_total': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '5000.00'}),
            'amount_paid': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0.00'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'payment_method': forms.Select(attrs={'class': 'form-select'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Optional payment transaction notes'}),
        }


class ClassroomForm(forms.ModelForm):
    class Meta:
        model = Classroom
        fields = ['name', 'grade_level', 'section', 'class_teacher', 'room_number', 'capacity', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Grade 10-A'}),
            'grade_level': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 10th Standard'}),
            'section': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. A'}),
            'class_teacher': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Dr. Rajesh Verma'}),
            'room_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Room 204'}),
            'capacity': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '40'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Details about this division...'}),
        }


class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter strong password'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Re-enter password'}))
    role = forms.ChoiceField(
        choices=[('staff', 'Faculty / Staff Member'), ('student', 'Student Account'), ('admin', 'System Administrator')],
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Choose username'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@domain.com'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")
        return cleaned_data
