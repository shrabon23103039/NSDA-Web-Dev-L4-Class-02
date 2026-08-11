from django import template
from django.contrib.auth.models import User, Group
from ..models import Student, Teacher

register = template.Library()

@register.simple_tag
def get_counts():
    return {
        'students': Student.objects.count(),
        'teachers': Teacher.objects.count(),
        'users': User.objects.count(),
        'groups': Group.objects.count(),
    }
