from django.contrib import admin
from .models import Book

# Register your models here.

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'average_rating')
    search_fields = ('title', 'author', 'category')
    list_filter = ('category',)
