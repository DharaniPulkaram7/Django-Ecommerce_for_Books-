from django.contrib import admin
from .models import Book

class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'stock')
    search_fields = ('title', 'author')
    list_filter = ('author',)

admin.site.register(Book, BookAdmin)
