from django.shortcuts import render
from .models import Course
from django.db.models import Q

def course_list(request):

    #reciveing data from browser
    language = request.GET.get('language','').strip()
    level = request.GET.get('level','').strip()
    search = request.GET.get('search','').strip()

    #reciveing all actived courses 
    courses = Course.objects.filter(is_active = True)

    #language filter
    if language:
        courses = courses.filter(language_slug = language)

    #level filter
    if level:
        courses = courses.filter(level_slug = level)    
    

    #searching by title and description 
    if search:
        courses = courses.filter(
            Q(title__icontains=search)|
            Q(short_description = search)
            )

    #ordering datas
    courses = courses.order_by('-created_at')

    context = {'courses':courses,
               'selected_language':language,
               'selected_level':level,
               'search_query':search,
               }
    return render(request, 'courses/course_list.html',context)