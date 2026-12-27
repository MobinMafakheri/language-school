from django.shortcuts import render
from .models import Course

def course_list(request):
    courses = Course.objects.filter(is_active = True).order_by('-created_at')
    context = {'courses':courses}
    return render(request, 'courses/course_list.html',context)