from django.shortcuts import render
# from courses.models import Course
# from teachers.models import Teacher

def home(request):
    context = {
        # 'featured_courses': Course.objects.all()[:3],
        # 'featured_teachers': Teacher.objects.all()[:4],
    }
    return render(request, 'home.html', context)