from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from students.models import Classroom, Student, FeeRecord
from django.utils import timezone
import datetime

class Command(BaseCommand):
    help = 'Seeds initial sample data for students, classrooms, fees, and default users'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.NOTICE("Seeding Student Record Management System data..."))

        # 1. Create Default Users
        users_data = [
            ('admin', 'admin@edutrack.edu', 'admin123', True, 'Super', 'Administrator'),
            ('teacher', 'teacher@edutrack.edu', 'teacher123', False, 'Sarah', 'Jenkins'),
            ('student_user', 'student@edutrack.edu', 'student123', False, 'Aarav', 'Patel'),
        ]

        for username, email, pwd, is_super, fn, ln in users_data:
            if not User.objects.filter(username=username).exists():
                if is_super:
                    User.objects.create_superuser(username=username, email=email, password=pwd, first_name=fn, last_name=ln)
                else:
                    User.objects.create_user(username=username, email=email, password=pwd, first_name=fn, last_name=ln)
                self.stdout.write(self.style.SUCCESS(f"Created user: {username} (pwd: {pwd})"))

        # 2. Create Classrooms
        classrooms_info = [
            {
                'name': 'Grade 10-A',
                'grade_level': '10th Standard',
                'section': 'A',
                'class_teacher': 'Dr. Robert Anderson',
                'room_number': 'Room 101',
                'capacity': 40,
                'description': 'Advanced Secondary batch focusing on STEM foundations.'
            },
            {
                'name': 'Grade 10-B',
                'grade_level': '10th Standard',
                'section': 'B',
                'class_teacher': 'Prof. Elena Rostova',
                'room_number': 'Room 102',
                'capacity': 40,
                'description': 'Secondary division with strong humanities & language focus.'
            },
            {
                'name': 'Grade 11 - Science',
                'grade_level': '11th Standard',
                'section': 'SCI',
                'class_teacher': 'Dr. Marcus Vance',
                'room_number': 'Lab 3B',
                'capacity': 35,
                'description': 'Physics, Chemistry, Advanced Mathematics & Biology.'
            },
            {
                'name': 'Grade 11 - Commerce',
                'grade_level': '11th Standard',
                'section': 'COM',
                'class_teacher': 'Mrs. Sunita Sharma',
                'room_number': 'Room 205',
                'capacity': 45,
                'description': 'Accountancy, Business Studies, Economics & Statistics.'
            },
            {
                'name': 'Grade 12 - Tech & AI',
                'grade_level': '12th Standard',
                'section': 'CS',
                'class_teacher': 'Prof. Alan Turing',
                'room_number': 'Innovation Hub',
                'capacity': 30,
                'description': 'Senior Computer Science, Python, AI & Robotics Track.'
            },
        ]

        classrooms = []
        for c in classrooms_info:
            obj, created = Classroom.objects.get_or_create(
                name=c['name'],
                defaults=c
            )
            classrooms.append(obj)

        self.stdout.write(self.style.SUCCESS(f"Created/Verified {len(classrooms)} Classrooms."))

        # 3. Create Sample Students
        sample_students = [
            {
                'student_id': 'STU-2026-1001',
                'roll_number': '101',
                'classroom': classrooms[0], # 10-A
                'first_name': 'Aarav',
                'last_name': 'Patel',
                'email': 'aarav.patel@student.edu',
                'phone': '+91 98201 44521',
                'gender': 'Male',
                'date_of_birth': datetime.date(2008, 5, 14),
                'blood_group': 'O+',
                'street_address': '402, Sunshine Heights, Linking Road',
                'city': 'Mumbai',
                'state': 'Maharashtra',
                'postal_code': '400050',
                'country': 'India',
                'guardian_name': 'Rajesh Patel',
                'guardian_relation': 'Father',
                'guardian_phone': '+91 98200 11223',
                'guardian_email': 'rajesh.patel@gmail.com',
                'status': 'Active',
            },
            {
                'student_id': 'STU-2026-1002',
                'roll_number': '102',
                'classroom': classrooms[0], # 10-A
                'first_name': 'Ananya',
                'last_name': 'Deshmukh',
                'email': 'ananya.d@student.edu',
                'phone': '+91 98332 55678',
                'gender': 'Female',
                'date_of_birth': datetime.date(2008, 9, 22),
                'blood_group': 'B+',
                'street_address': 'Flat 12, Gulmohar Enclave, Shivaji Park',
                'city': 'Pune',
                'state': 'Maharashtra',
                'postal_code': '411004',
                'country': 'India',
                'guardian_name': 'Meera Deshmukh',
                'guardian_relation': 'Mother',
                'guardian_phone': '+91 98330 99887',
                'guardian_email': 'meera.deshmukh@gmail.com',
                'status': 'Active',
            },
            {
                'student_id': 'STU-2026-1003',
                'roll_number': '201',
                'classroom': classrooms[2], # 11-Science
                'first_name': 'Rohan',
                'last_name': 'Kapoor',
                'email': 'rohan.k@student.edu',
                'phone': '+91 98110 33445',
                'gender': 'Male',
                'date_of_birth': datetime.date(2007, 11, 3),
                'blood_group': 'A+',
                'street_address': 'C-44, Sector 62',
                'city': 'Noida',
                'state': 'Uttar Pradesh',
                'postal_code': '201301',
                'country': 'India',
                'guardian_name': 'Sanjay Kapoor',
                'guardian_relation': 'Father',
                'guardian_phone': '+91 98111 88776',
                'guardian_email': 'sanjay.kapoor@corp.in',
                'status': 'Active',
            },
            {
                'student_id': 'STU-2026-1004',
                'roll_number': '202',
                'classroom': classrooms[2], # 11-Science
                'first_name': 'Diya',
                'last_name': 'Menon',
                'email': 'diya.menon@student.edu',
                'phone': '+91 97441 22334',
                'gender': 'Female',
                'date_of_birth': datetime.date(2007, 3, 19),
                'blood_group': 'AB+',
                'street_address': 'Palm Meadows Villa 18, Whitefield',
                'city': 'Bengaluru',
                'state': 'Karnataka',
                'postal_code': '560066',
                'country': 'India',
                'guardian_name': 'Gopal Menon',
                'guardian_relation': 'Father',
                'guardian_phone': '+91 97440 11992',
                'guardian_email': 'gopal.menon@gmail.com',
                'status': 'Active',
            },
            {
                'student_id': 'STU-2026-1005',
                'roll_number': '301',
                'classroom': classrooms[3], # 11-Commerce
                'first_name': 'Vikram',
                'last_name': 'Singhania',
                'email': 'vikram.s@student.edu',
                'phone': '+91 98991 77665',
                'gender': 'Male',
                'date_of_birth': datetime.date(2007, 7, 8),
                'blood_group': 'O-',
                'street_address': '88, Alipore Road, Near Zoo',
                'city': 'Kolkata',
                'state': 'West Bengal',
                'postal_code': '700027',
                'country': 'India',
                'guardian_name': 'Kavita Singhania',
                'guardian_relation': 'Mother',
                'guardian_phone': '+91 98990 00112',
                'guardian_email': 'kavita.singh@gmail.com',
                'status': 'Active',
            },
            {
                'student_id': 'STU-2026-1006',
                'roll_number': '401',
                'classroom': classrooms[4], # 12-Tech
                'first_name': 'Zoya',
                'last_name': 'Khan',
                'email': 'zoya.khan@student.edu',
                'phone': '+91 96550 44332',
                'gender': 'Female',
                'date_of_birth': datetime.date(2006, 12, 1),
                'blood_group': 'A-',
                'street_address': 'House 14, Banjara Hills Road No. 3',
                'city': 'Hyderabad',
                'state': 'Telangana',
                'postal_code': '500034',
                'country': 'India',
                'guardian_name': 'Imran Khan',
                'guardian_relation': 'Father',
                'guardian_phone': '+91 96555 77889',
                'guardian_email': 'imran.khan@gmail.com',
                'status': 'Active',
            },
            {
                'student_id': 'STU-2026-1007',
                'roll_number': '103',
                'classroom': classrooms[1], # 10-B
                'first_name': 'Kabir',
                'last_name': 'Mehta',
                'email': 'kabir.m@student.edu',
                'phone': '+91 98212 99881',
                'gender': 'Male',
                'date_of_birth': datetime.date(2008, 4, 11),
                'blood_group': 'B-',
                'street_address': 'B-104, Royal Palms, Goregaon East',
                'city': 'Mumbai',
                'state': 'Maharashtra',
                'postal_code': '400065',
                'country': 'India',
                'guardian_name': 'Alok Mehta',
                'guardian_relation': 'Father',
                'guardian_phone': '+91 98210 22334',
                'guardian_email': 'alok.mehta@gmail.com',
                'status': 'Active',
            },
            {
                'student_id': 'STU-2026-1008',
                'roll_number': '402',
                'classroom': classrooms[4], # 12-Tech
                'first_name': 'Ishaan',
                'last_name': 'Gupta',
                'email': 'ishaan.g@student.edu',
                'phone': '+91 99100 55441',
                'gender': 'Male',
                'date_of_birth': datetime.date(2006, 8, 29),
                'blood_group': 'O+',
                'street_address': 'Plot 55, South City 1',
                'city': 'Gurugram',
                'state': 'Haryana',
                'postal_code': '122001',
                'country': 'India',
                'guardian_name': 'Deepak Gupta',
                'guardian_relation': 'Father',
                'guardian_phone': '+91 99101 22334',
                'guardian_email': 'deepak.gupta@corp.in',
                'status': 'Active',
            }
        ]

        created_students = []
        for sdata in sample_students:
            s_id = sdata['student_id']
            student, created = Student.objects.update_or_create(
                student_id=s_id,
                defaults=sdata
            )
            created_students.append(student)

        self.stdout.write(self.style.SUCCESS(f"Created/Verified {len(created_students)} Students."))

        # 4. Create Fee Records
        today = timezone.now().date()
        past_due = today - datetime.timedelta(days=15)
        future_due = today + datetime.timedelta(days=30)

        fees_data = [
            # Aarav - Fully Paid
            {
                'student': created_students[0],
                'invoice_no': 'INV-2026-1001A',
                'fee_type': 'Tuition Fee',
                'term': 'Term 1 (2025-2026)',
                'amount_total': 25000.00,
                'amount_paid': 25000.00,
                'due_date': past_due,
                'paid_date': past_due - datetime.timedelta(days=5),
                'payment_method': 'UPI / Online',
                'remarks': 'Annual tuition semester 1 cleared via GooglePay.'
            },
            {
                'student': created_students[0],
                'invoice_no': 'INV-2026-1001B',
                'fee_type': 'Laboratory & Science Fee',
                'term': 'Annual 2025-2026',
                'amount_total': 6000.00,
                'amount_paid': 6000.00,
                'due_date': past_due,
                'paid_date': past_due,
                'payment_method': 'Credit/Debit Card',
                'remarks': 'Science lab kit & safety gears.'
            },
            # Ananya - Partially Paid
            {
                'student': created_students[1],
                'invoice_no': 'INV-2026-1002A',
                'fee_type': 'Tuition Fee',
                'term': 'Term 1 (2025-2026)',
                'amount_total': 25000.00,
                'amount_paid': 15000.00,
                'due_date': future_due,
                'paid_date': today - datetime.timedelta(days=2),
                'payment_method': 'Net Banking',
                'remarks': 'Part payment of ₹15,000 received. Balance ₹10,000 due next month.'
            },
            # Rohan - Overdue
            {
                'student': created_students[2],
                'invoice_no': 'INV-2026-1003A',
                'fee_type': 'Tuition Fee',
                'term': 'Term 1 (2025-2026)',
                'amount_total': 28000.00,
                'amount_paid': 0.00,
                'due_date': past_due,
                'paid_date': None,
                'payment_method': 'UPI / Online',
                'remarks': 'Payment reminder SMS & Email sent to guardian.'
            },
            # Diya - Fully Paid
            {
                'student': created_students[3],
                'invoice_no': 'INV-2026-1004A',
                'fee_type': 'Tuition Fee',
                'term': 'Term 1 (2025-2026)',
                'amount_total': 28000.00,
                'amount_paid': 28000.00,
                'due_date': past_due,
                'paid_date': past_due - datetime.timedelta(days=10),
                'payment_method': 'Net Banking',
                'remarks': 'Early bird discount applied and paid in full.'
            },
            {
                'student': created_students[3],
                'invoice_no': 'INV-2026-1004B',
                'fee_type': 'Transport & Bus Fee',
                'term': 'Quarter 1',
                'amount_total': 7500.00,
                'amount_paid': 7500.00,
                'due_date': past_due,
                'paid_date': past_due,
                'payment_method': 'UPI / Online',
                'remarks': 'Whitefield Route Bus #4 Pass issued.'
            },
            # Vikram - Pending
            {
                'student': created_students[4],
                'invoice_no': 'INV-2026-1005A',
                'fee_type': 'Tuition Fee',
                'term': 'Term 1 (2025-2026)',
                'amount_total': 26000.00,
                'amount_paid': 0.00,
                'due_date': future_due,
                'paid_date': None,
                'payment_method': 'UPI / Online',
                'remarks': 'Due by end of this month.'
            },
            # Zoya - Fully Paid
            {
                'student': created_students[5],
                'invoice_no': 'INV-2026-1006A',
                'fee_type': 'Tuition Fee',
                'term': 'Term 1 (2025-2026)',
                'amount_total': 30000.00,
                'amount_paid': 30000.00,
                'due_date': future_due,
                'paid_date': today,
                'payment_method': 'Credit/Debit Card',
                'remarks': 'Tech lab & Robotics session dues included.'
            },
            # Kabir - Overdue
            {
                'student': created_students[6],
                'invoice_no': 'INV-2026-1007A',
                'fee_type': 'Tuition Fee',
                'term': 'Term 1 (2025-2026)',
                'amount_total': 25000.00,
                'amount_paid': 5000.00,
                'due_date': past_due,
                'paid_date': past_due - datetime.timedelta(days=20),
                'payment_method': 'Cash',
                'remarks': 'Token deposit of ₹5,000 paid at counter.'
            },
            # Ishaan - Pending
            {
                'student': created_students[7],
                'invoice_no': 'INV-2026-1008A',
                'fee_type': 'Tuition Fee',
                'term': 'Term 1 (2025-2026)',
                'amount_total': 30000.00,
                'amount_paid': 0.00,
                'due_date': future_due,
                'paid_date': None,
                'payment_method': 'UPI / Online',
                'remarks': 'New term enrollment dues.'
            },
        ]

        for fdata in fees_data:
            inv = fdata['invoice_no']
            FeeRecord.objects.update_or_create(
                invoice_no=inv,
                defaults=fdata
            )

        self.stdout.write(self.style.SUCCESS(f"Created/Verified {len(fees_data)} Fee Invoices & Payment Records."))
        self.stdout.write(self.style.SUCCESS("[SUCCESS] All seed data initialized successfully!"))
