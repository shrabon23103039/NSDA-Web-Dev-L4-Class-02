from django.contrib import admin
from .models import Student, Teacher


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'student_id',
        'first_name',
        'last_name',
        'department',
        'semester',
        'cgpa',
        'email',
        'phone_number',
    )
    search_fields = ('student_id', 'first_name', 'last_name', 'email', 'department')
    list_filter = ('department', 'semester', 'gender', 'admission_year')
    ordering = ('student_id',)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        'teacher_id',
        'first_name',
        'last_name',
        'department',
        'designation',
        'email',
        'phone_number',
        'joining_date',
    )
    search_fields = ('teacher_id', 'first_name', 'last_name', 'email', 'department')
    list_filter = ('department', 'designation', 'gender')
    ordering = ('teacher_id',)


# Admin site branding
admin.site.site_header = "School Management"
admin.site.site_title = "School Management System"
admin.site.index_title = "Dashboard"