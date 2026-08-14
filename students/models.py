from django.db import models
from django.utils import timezone
from datetime import date
import random
import string

class Classroom(models.Model):
    name = models.CharField(max_length=100, help_text="e.g. Grade 10-A, Grade 12 Science")
    grade_level = models.CharField(max_length=50, help_text="e.g. 10th Standard")
    section = models.CharField(max_length=10, help_text="e.g. A, B, C")
    class_teacher = models.CharField(max_length=100, help_text="Lead Faculty / Teacher Name")
    room_number = models.CharField(max_length=30, default="Room 101")
    capacity = models.PositiveIntegerField(default=40)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['grade_level', 'section', 'name']

    def __str__(self):
        return f"{self.name} ({self.grade_level})"

    @property
    def total_students(self):
        return self.students.count()

    @property
    def paid_students_count(self):
        return self.students.filter(fees__payment_status='Paid').distinct().count()


class Student(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    BLOOD_GROUP_CHOICES = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
    ]

    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
        ('Graduated', 'Graduated'),
        ('Suspended', 'Suspended'),
    ]

    GUARDIAN_RELATION_CHOICES = [
        ('Father', 'Father'),
        ('Mother', 'Mother'),
        ('Guardian', 'Guardian'),
        ('Other', 'Other'),
    ]

    # Academic & Identification
    student_id = models.CharField(max_length=30, unique=True, blank=True, help_text="Unique Student Roll/ID (e.g. STU-2026-001)")
    roll_number = models.CharField(max_length=20, help_text="Class Roll Number")
    classroom = models.ForeignKey(Classroom, on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    admission_date = models.DateField(default=timezone.now)
    academic_year = models.CharField(max_length=20, default='2025-2026')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')

    # Personal Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=25, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='Male')
    date_of_birth = models.DateField(help_text="YYYY-MM-DD")
    blood_group = models.CharField(max_length=10, choices=BLOOD_GROUP_CHOICES, default='O+')
    photo = models.ImageField(upload_to='students/photos/', blank=True, null=True)

    # Address Details
    street_address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100, default='India')

    # Guardian Details
    guardian_name = models.CharField(max_length=100)
    guardian_relation = models.CharField(max_length=30, choices=GUARDIAN_RELATION_CHOICES, default='Father')
    guardian_phone = models.CharField(max_length=25)
    guardian_email = models.EmailField(blank=True, null=True)

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"

    def save(self, *args, **kwargs):
        if not self.student_id:
            # Auto-generate unique ID e.g. STU-2026-XXXX
            year = timezone.now().year
            rand_suffix = ''.join(random.choices(string.digits, k=4))
            self.student_id = f"STU-{year}-{rand_suffix}"
            while Student.objects.filter(student_id=self.student_id).exists():
                rand_suffix = ''.join(random.choices(string.digits, k=4))
                self.student_id = f"STU-{year}-{rand_suffix}"
        super().save(*args, **kwargs)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def age(self):
        if self.date_of_birth:
            today = date.today()
            return today.year - self.date_of_birth.year - (
                (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
            )
        return "N/A"

    @property
    def full_address(self):
        parts = [self.street_address, self.city, self.state, self.postal_code, self.country]
        return ", ".join(p for p in parts if p)

    @property
    def total_fee_amount(self):
        return sum(f.amount_total for f in self.fees.all()) or 0

    @property
    def total_fee_paid(self):
        return sum(f.amount_paid for f in self.fees.all()) or 0

    @property
    def total_fee_due(self):
        return self.total_fee_amount - self.total_fee_paid

    @property
    def overall_fee_status(self):
        fees = self.fees.all()
        if not fees.exists():
            return 'No Invoices'
        total = self.total_fee_amount
        paid = self.total_fee_paid
        if paid >= total and total > 0:
            return 'Paid'
        elif paid > 0:
            return 'Partial'
        elif any(f.is_overdue for f in fees):
            return 'Overdue'
        return 'Pending'


class FeeRecord(models.Model):
    FEE_TYPE_CHOICES = [
        ('Tuition Fee', 'Tuition Fee'),
        ('Examination Fee', 'Examination Fee'),
        ('Laboratory & Science Fee', 'Laboratory & Science Fee'),
        ('Library & Sports Fee', 'Library & Sports Fee'),
        ('Transport & Bus Fee', 'Transport & Bus Fee'),
        ('Annual Admission Fee', 'Annual Admission Fee'),
    ]

    STATUS_CHOICES = [
        ('Paid', 'Paid'),
        ('Partial', 'Partial'),
        ('Pending', 'Pending'),
        ('Overdue', 'Overdue'),
    ]

    PAYMENT_METHOD_CHOICES = [
        ('UPI / Online', 'UPI / Online (GPay/PhonePe)'),
        ('Credit/Debit Card', 'Credit / Debit Card'),
        ('Net Banking', 'Net Banking / IMPS'),
        ('Cash', 'Cash Counter'),
        ('Cheque / DD', 'Cheque / Demand Draft'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='fees')
    invoice_no = models.CharField(max_length=40, unique=True, blank=True)
    fee_type = models.CharField(max_length=50, choices=FEE_TYPE_CHOICES, default='Tuition Fee')
    term = models.CharField(max_length=50, default='Semester 1 / Academic Session')
    amount_total = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    due_date = models.DateField()
    paid_date = models.DateField(blank=True, null=True)
    payment_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    payment_method = models.CharField(max_length=40, choices=PAYMENT_METHOD_CHOICES, default='UPI / Online', blank=True)
    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.invoice_no} - {self.student.full_name} ({self.fee_type})"

    def save(self, *args, **kwargs):
        if not self.invoice_no:
            year = timezone.now().year
            rand_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
            self.invoice_no = f"INV-{year}-{rand_code}"
            while FeeRecord.objects.filter(invoice_no=self.invoice_no).exists():
                rand_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
                self.invoice_no = f"INV-{year}-{rand_code}"

        # Calculate status automatically based on payments and due date
        if self.amount_paid >= self.amount_total and self.amount_total > 0:
            self.payment_status = 'Paid'
            if not self.paid_date:
                self.paid_date = timezone.now().date()
        elif self.amount_paid > 0:
            self.payment_status = 'Partial'
        elif self.due_date < timezone.now().date():
            self.payment_status = 'Overdue'
        else:
            self.payment_status = 'Pending'

        super().save(*args, **kwargs)

    @property
    def balance_due(self):
        return max(0, self.amount_total - self.amount_paid)

    @property
    def is_overdue(self):
        return self.payment_status != 'Paid' and self.due_date < timezone.now().date()
