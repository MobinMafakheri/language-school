from django.shortcuts import render
from .models import News 
# Create your views here.
def news(request):
    news=News.objects.all()
    context={
        "news_items":news
    }
    
    return render(request,"news/news_list.html",context)