from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='home'),
    path('about/', views.about, name='about'),
    path('add/', views.add_book, name='add_book'),
    path('books/', views.book_list, name='book_list'),
    path('detail/<int:id>/', views.book_detail, name='book_detail'),
    path('edit/<int:id>/', views.edit_book, name='edit_book'),
    path('delete/<int:id>/', views.delete_book, name='delete_book'),
]
