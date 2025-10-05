from django.shortcuts import redirect, get_object_or_404 , render
from django.shortcuts import redirect, get_object_or_404, render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ReviewForm
from books.models import Book

# Create your views here.

@login_required
def add_review(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            review.save()
            messages.success(request, "Review submitted!")
            return redirect('book_detail', pk=book.pk)
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ReviewForm()
    return render(request, 'reviews/review_form.html', {'form': form, 'book': book})
