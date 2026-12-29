from django.shortcuts import render
from courses.models import Course
from teachers.models import Teacher

def home(request):
    featured_courses = Course.objects.filter(
        is_active = True,
        is_featured = True
        ).order_by('-created_at')[:2]

    featured_teacher = Teacher.objects.filter(
        is_featured = True
        ).order_by('-created_at')[:1]
    
    context = {
        'featured_courses': featured_courses,
        'featured_teachers': featured_teacher
    }
    return render(request, 'home.html', context)