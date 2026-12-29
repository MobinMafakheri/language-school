from django.shortcuts import render,get_object_or_404
from .models import Book
# Create your views here.
def shop(request):
    book=Book.objects.all()
    
    context={
        "books":book
    }
    
    return render(request,"shop/book_list.html",context)

def detail_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "shop/book_detail.html", {"book": book})
