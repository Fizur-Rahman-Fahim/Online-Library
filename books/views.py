from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Book

# Create your views here.

def book_list(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    books = Book.objects.all()

    if query:
        books = books.filter(title__icontains=query) | books.filter(author__icontains=query)
    if category:
        books = books.filter(category__icontains=category)

    paginator = Paginator(books.order_by('title'), 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'books/book_list.html', {
        'page_obj': page_obj,
        'query': query,
        'category': category,
    })

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    avg_rating = book.average_rating()
    return render(request, 'books/book_detail.html', {
        'book': book,
        'avg_rating': avg_rating,
    })
