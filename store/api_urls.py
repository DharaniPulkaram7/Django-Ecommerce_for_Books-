from django.urls import path
from . import views
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Optional: simple root handler for /api/
@api_view(['GET'])
def api_home(request):
    return Response({"message": "API is working!"})

urlpatterns = [
    path('', api_home, name='api-home'),  # Handles /api/

    # Books
    path('books/', views.get_books, name='api-books'),
    path('books/<int:pk>/', views.get_book_details, name='api-book-detail'),

    # Auth
    path('auth/register/', views.api_register, name='api-register'),
    path('auth/login/', views.api_login, name='api-login'),
    path('auth/logout/', views.api_logout, name='api-logout'),
]