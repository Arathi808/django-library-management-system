
from django.shortcuts import render, redirect, get_object_or_404
from .forms import BookForm
from django.contrib import messages
from .models import Book
from django.core.paginator import Paginator
from django.db.models import Q

def about(request):
    return render(request, 'books/about.html')

def add_book(request):

    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Book added successfully!")
            return redirect('add_book')

    else:
        form = BookForm()

    return render(request, 'books/add_book.html', {'form': form})


def book_list(request):

    books = Book.objects.all()

    search = request.GET.get('search')
    genre = request.GET.get('genre')

    if search:
        books = books.filter(
            Q(title__icontains=search) |
            Q(author__icontains=search) |
            Q(isbn__icontains=search)
        )

    if genre:
        books = books.filter(genre=genre)

    paginator = Paginator(books, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'books/book_list.html', {
        'page_obj': page_obj,
        'search': search,
        'genre': genre,
        'genre_choices': Book.GENRE_CHOICES
    })


def book_detail(request, id):

    book = get_object_or_404(Book, id=id)

    return render(request, 'books/book_detail.html', {'book': book})


def edit_book(request, id):

    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            messages.success(request, "Book updated successfully!")
            return redirect('book_list')

    else:
        form = BookForm(instance=book)

    return render(request, 'books/edit_book.html', {'form': form})


def delete_book(request, id):

    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()
        messages.success(request, "Book deleted successfully!")
        return redirect('book_list')

    return render(request, 'books/delete_book.html', {'book': book})

