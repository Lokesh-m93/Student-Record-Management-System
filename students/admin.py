from django.contrib import admin
from .models import Classroom, Student, FeeRecord

@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('name', 'grade_level', 'section', 'class_teacher', 'room_number', 'capacity', 'total_students')
    search_fields = ('name', 'class_teacher', 'room_number')
    list_filter = ('grade_level', 'section')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'full_name', 'classroom', 'roll_number', 'gender', 'phone', 'city', 'overall_fee_status', 'status')
    search_fields = ('student_id', 'first_name', 'last_name', 'roll_number', 'phone', 'email', 'city')
    list_filter = ('status', 'gender', 'blood_group', 'classroom', 'academic_year')
    date_hierarchy = 'admission_date'

@admin.register(FeeRecord)
class FeeRecordAdmin(admin.ModelAdmin):
    list_display = ('invoice_no', 'student', 'fee_type', 'term', 'amount_total', 'amount_paid', 'balance_due', 'due_date', 'payment_status')
    search_fields = ('invoice_no', 'student__first_name', 'student__last_name', 'student__student_id')
    list_filter = ('payment_status', 'fee_type', 'payment_method')
    date_hierarchy = 'due_date'
