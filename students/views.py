from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, Count
from django.core.paginator import Paginator
from django.http import HttpResponse, JsonResponse
from django.utils import timezone
import csv

from .models import Student, Classroom, FeeRecord
from .forms import StudentForm, FeeRecordForm, ClassroomForm, UserRegistrationForm

def landing_view(request):
    """Public showcase landing page with statistics and key highlights."""
    total_students = Student.objects.filter(status='Active').count()
    total_classes = Classroom.objects.count()
    total_revenue = FeeRecord.objects.filter(payment_status='Paid').aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
    recent_students = Student.objects.select_related('classroom').order_by('-created_at')[:4]
    
    context = {
        'total_students': total_students,
        'total_classes': total_classes,
        'total_revenue': total_revenue,
        'recent_students': recent_students,
    }
    return render(request, 'landing.html', context)


def login_view(request):
    """User authentication with demo quick-login support."""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        demo_role = request.POST.get('demo_role')

        if demo_role:
            # Quick demo login handler
            if demo_role == 'admin':
                username, password = 'admin', 'admin123'
            elif demo_role == 'teacher':
                username, password = 'teacher', 'teacher123'
            elif demo_role == 'student':
                username, password = 'student_user', 'student123'

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
        else:
            messages.error(request, "Invalid username or password. Please try again.")

    return render(request, 'auth/login.html')


def register_view(request):
    """User registration view."""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors in the registration form.")
    else:
        form = UserRegistrationForm()

    return render(request, 'auth/register.html', {'form': form})


def logout_view(request):
    """Sign out the current user."""
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('landing')


@login_required
def dashboard_view(request):
    """Main administrative and academic dashboard."""
    students = Student.objects.select_related('classroom').all()
    total_students = students.count()
    active_students = students.filter(status='Active').count()
    total_classes = Classroom.objects.count()
    
    # Financial statistics
    fees = FeeRecord.objects.all()
    total_invoiced = fees.aggregate(Sum('amount_total'))['amount_total__sum'] or 0
    total_collected = fees.aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
    pending_fees = total_invoiced - total_collected
    overdue_count = fees.filter(payment_status='Overdue').count()

    recent_students = students.order_by('-created_at')[:6]
    recent_transactions = FeeRecord.objects.select_related('student').order_by('-created_at')[:5]
    classrooms = Classroom.objects.annotate(student_count=Count('students'))[:5]

    context = {
        'total_students': total_students,
        'active_students': active_students,
        'total_classes': total_classes,
        'total_invoiced': total_invoiced,
        'total_collected': total_collected,
        'pending_fees': pending_fees,
        'overdue_count': overdue_count,
        'recent_students': recent_students,
        'recent_transactions': recent_transactions,
        'classrooms': classrooms,
    }
    return render(request, 'dashboard.html', context)


@login_required
def student_list_view(request):
    """Overall Student Records Page with advanced search, filtering, and pagination."""
    query = request.GET.get('q', '').strip()
    class_filter = request.GET.get('classroom', '')
    gender_filter = request.GET.get('gender', '')
    status_filter = request.GET.get('status', '')
    fee_filter = request.GET.get('fee_status', '')
    view_mode = request.GET.get('view', 'table') # 'table' or 'grid'

    students = Student.objects.select_related('classroom').prefetch_related('fees').all()

    if query:
        students = students.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(student_id__icontains=query) |
            Q(roll_number__icontains=query) |
            Q(phone__icontains=query) |
            Q(email__icontains=query) |
            Q(city__icontains=query)
        )

    if class_filter:
        students = students.filter(classroom_id=class_filter)

    if gender_filter:
        students = students.filter(gender=gender_filter)

    if status_filter:
        students = students.filter(status=status_filter)

    # Fee status filter (in-memory or evaluation if needed)
    if fee_filter:
        filtered_pks = []
        for s in students:
            if s.overall_fee_status.lower() == fee_filter.lower():
                filtered_pks.append(s.pk)
        students = students.filter(pk__in=filtered_pks)

    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    classrooms = Classroom.objects.all()

    context = {
        'page_obj': page_obj,
        'students': page_obj.object_list,
        'total_count': students.count(),
        'classrooms': classrooms,
        'query': query,
        'class_filter': class_filter,
        'gender_filter': gender_filter,
        'status_filter': status_filter,
        'fee_filter': fee_filter,
        'view_mode': view_mode,
    }
    return render(request, 'students/list.html', context)


@login_required
def student_detail_view(request, pk):
    """Complete student profile, address details, and digital ID badge view."""
    student = get_object_or_404(Student.objects.select_related('classroom').prefetch_related('fees'), pk=pk)
    fee_records = student.fees.all().order_by('-created_at')
    
    context = {
        'student': student,
        'fee_records': fee_records,
    }
    return render(request, 'students/detail.html', context)


@login_required
def student_id_card_view(request, pk):
    """Dedicated printable Student ID Card view."""
    student = get_object_or_404(Student.objects.select_related('classroom'), pk=pk)
    return render(request, 'students/id_card.html', {'student': student})


@login_required
def student_create_view(request):
    """Create a new student record."""
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Student '{student.full_name}' ({student.student_id}) enrolled successfully!")
            return redirect('student_detail', pk=student.pk)
        else:
            messages.error(request, "Failed to create student. Please verify the form inputs.")
    else:
        form = StudentForm()

    return render(request, 'students/form.html', {'form': form, 'title': 'Enroll New Student'})


@login_required
def student_edit_view(request, pk):
    """Edit an existing student record."""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Record for '{student.full_name}' updated successfully!")
            return redirect('student_detail', pk=student.pk)
        else:
            messages.error(request, "Failed to update record. Please check the form errors.")
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/form.html', {'form': form, 'student': student, 'title': f'Edit {student.full_name}'})


@login_required
def student_delete_view(request, pk):
    """Delete a student record."""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        name = student.full_name
        student.delete()
        messages.warning(request, f"Student '{name}' has been deleted from records.")
        return redirect('student_list')
    return render(request, 'students/confirm_delete.html', {'student': student})


@login_required
def export_students_csv(request):
    """Export all student records to CSV file."""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="students_records_{timezone.now().strftime("%Y%m%d")}.csv"'

    writer = csv.writer(response)
    writer.writerow([
        'Student ID', 'Roll No', 'Full Name', 'Gender', 'DOB', 'Class',
        'Phone', 'Email', 'Address', 'City', 'State', 'Postal Code',
        'Guardian Name', 'Guardian Phone', 'Status', 'Total Fee', 'Paid Fee', 'Due Fee'
    ])

    for s in Student.objects.select_related('classroom').prefetch_related('fees').all():
        writer.writerow([
            s.student_id,
            s.roll_number,
            s.full_name,
            s.gender,
            s.date_of_birth,
            s.classroom.name if s.classroom else 'Unassigned',
            s.phone,
            s.email,
            s.street_address,
            s.city,
            s.state,
            s.postal_code,
            s.guardian_name,
            s.guardian_phone,
            s.status,
            s.total_fee_amount,
            s.total_fee_paid,
            s.total_fee_due
        ])

    return response


# --- Fees Management Views ---

@login_required
def fees_list_view(request):
    """Fees Management overview page with status filters and metrics."""
    status_filter = request.GET.get('status', '')
    fee_type_filter = request.GET.get('type', '')
    search_q = request.GET.get('q', '').strip()

    fees = FeeRecord.objects.select_related('student', 'student__classroom').all()

    if search_q:
        fees = fees.filter(
            Q(invoice_no__icontains=search_q) |
            Q(student__first_name__icontains=search_q) |
            Q(student__last_name__icontains=search_q) |
            Q(student__student_id__icontains=search_q)
        )

    if status_filter:
        fees = fees.filter(payment_status=status_filter)

    if fee_type_filter:
        fees = fees.filter(fee_type=fee_type_filter)

    # Metrics
    all_fees = FeeRecord.objects.all()
    total_invoiced = all_fees.aggregate(Sum('amount_total'))['amount_total__sum'] or 0
    total_collected = all_fees.aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
    total_balance = total_invoiced - total_collected
    paid_count = all_fees.filter(payment_status='Paid').count()
    overdue_count = all_fees.filter(payment_status='Overdue').count()

    paginator = Paginator(fees, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'fees': page_obj.object_list,
        'total_invoiced': total_invoiced,
        'total_collected': total_collected,
        'total_balance': total_balance,
        'paid_count': paid_count,
        'overdue_count': overdue_count,
        'status_filter': status_filter,
        'fee_type_filter': fee_type_filter,
        'search_q': search_q,
    }
    return render(request, 'fees/list.html', context)


@login_required
def fee_create_view(request):
    """Create a new fee record / invoice."""
    student_id = request.GET.get('student_id')
    initial_data = {}
    if student_id:
        student = get_object_or_404(Student, pk=student_id)
        initial_data['student'] = student

    if request.method == 'POST':
        form = FeeRecordForm(request.POST)
        if form.is_valid():
            fee = form.save()
            messages.success(request, f"Invoice #{fee.invoice_no} generated for {fee.student.full_name}!")
            return redirect('fees_list')
        else:
            messages.error(request, "Error creating fee invoice. Please check the inputs.")
    else:
        form = FeeRecordForm(initial=initial_data)

    return render(request, 'fees/form.html', {'form': form, 'title': 'Generate Fee Invoice'})


@login_required
def fee_pay_view(request, pk):
    """Record a payment for an existing fee invoice."""
    fee = get_object_or_404(FeeRecord, pk=pk)
    if request.method == 'POST':
        pay_amount = float(request.POST.get('pay_amount', 0))
        method = request.POST.get('payment_method', 'UPI / Online')
        
        if pay_amount > 0:
            fee.amount_paid = float(fee.amount_paid) + pay_amount
            fee.payment_method = method
            fee.paid_date = timezone.now().date()
            fee.save()
            messages.success(request, f"Payment of ₹{pay_amount:.2f} recorded for Invoice #{fee.invoice_no}.")
            return redirect('fee_receipt', pk=fee.pk)
        else:
            messages.error(request, "Please enter a valid payment amount.")

    return redirect('fees_list')


@login_required
def fee_receipt_view(request, pk):
    """Official printable fee receipt / invoice."""
    fee = get_object_or_404(FeeRecord.objects.select_related('student', 'student__classroom'), pk=pk)
    return render(request, 'fees/receipt.html', {'fee': fee})


# --- Classrooms & Academic Views ---

@login_required
def classroom_list_view(request):
    """Classrooms overview with teacher, room, and student metrics."""
    classrooms = Classroom.objects.annotate(
        total_enrolled=Count('students')
    ).all()

    context = {
        'classrooms': classrooms,
    }
    return render(request, 'classes/list.html', context)


@login_required
def classroom_detail_view(request, pk):
    """Roster and details of students enrolled in a specific class."""
    classroom = get_object_or_404(Classroom, pk=pk)
    students = classroom.students.all()

    context = {
        'classroom': classroom,
        'students': students,
    }
    return render(request, 'classes/detail.html', context)


@login_required
def classroom_create_view(request):
    """Create a new classroom / section."""
    if request.method == 'POST':
        form = ClassroomForm(request.POST)
        if form.is_valid():
            classroom = form.save()
            messages.success(request, f"Class '{classroom.name}' created successfully!")
            return redirect('classroom_list')
        else:
            messages.error(request, "Failed to create class. Check fields.")
    else:
        form = ClassroomForm()

    return render(request, 'classes/form.html', {'form': form, 'title': 'Create New Class / Section'})
