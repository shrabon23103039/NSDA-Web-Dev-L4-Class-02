from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

GENDER_CHOICES = [
    ('Male', 'Male'),
    ('Female', 'Female'),
    ('Other', 'Other'),
]

SEMESTER_CHOICES = [
    ('1st', '1st Semester'),
    ('2nd', '2nd Semester'),
    ('3rd', '3rd Semester'),
    ('4th', '4th Semester'),
    ('5th', '5th Semester'),
    ('6th', '6th Semester'),
    ('7th', '7th Semester'),
    ('8th', '8th Semester'),
]

BLOOD_GROUP_CHOICES = [
    ('A+', 'A+'),
    ('A-', 'A-'),
    ('B+', 'B+'),
    ('B-', 'B-'),
    ('AB+', 'AB+'),
    ('AB-', 'AB-'),
    ('O+', 'O+'),
    ('O-', 'O-'),
]

DESIGNATION_CHOICES = [
    ('Professor', 'Professor'),
    ('Associate Professor', 'Associate Professor'),
    ('Assistant Professor', 'Assistant Professor'),
    ('Lecturer', 'Lecturer'),
]


class Student(models.Model):
    first_name = models.CharField(max_length=50, default='')
    last_name = models.CharField(max_length=50, default='')
    student_id = models.CharField(max_length=20, unique=True, default='')
    email = models.EmailField(default='')
    phone_number = models.CharField(max_length=20, default='')
    department = models.CharField(max_length=100, default='')
    date_of_birth = models.DateField(default='2000-01-01')
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='Male')
    address = models.TextField(default='')
    cgpa = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=0.00,
        validators=[MinValueValidator(0.00), MaxValueValidator(4.00)]
    )
    semester = models.CharField(max_length=20, choices=SEMESTER_CHOICES, default='1st')
    admission_year = models.IntegerField(default=2024)
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUP_CHOICES, blank=True, null=True)
    guardian_name = models.CharField(max_length=100, default='')
    guardian_phone = models.CharField(max_length=20, default='')
    created_at = models.DateTimeField(default=timezone.now)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"


class Teacher(models.Model):
    first_name = models.CharField(max_length=50, default='')
    last_name = models.CharField(max_length=50, default='')
    teacher_id = models.CharField(max_length=20, unique=True, default='')
    email = models.EmailField(default='')
    phone_number = models.CharField(max_length=20, default='')
    department = models.CharField(max_length=100, default='')
    designation = models.CharField(max_length=50, choices=DESIGNATION_CHOICES, default='Lecturer')
    specialization = models.CharField(max_length=100, default='')
    joining_date = models.DateField(default='2020-01-01')
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='Male')
    office_room = models.CharField(max_length=20, default='')
    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=50000.00,
        validators=[MinValueValidator(0.00)]
    )
    address = models.TextField(default='')
    created_at = models.DateTimeField(default=timezone.now)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.teacher_id})"