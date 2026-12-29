from django.urls import path,include
from .views import shop,detail_book


urlpatterns = [
    path('',shop,name="book_list"),
    path('<int:pk>/', detail_book, name='book_detail'),

]