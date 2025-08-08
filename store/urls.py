from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),                             # Home page
    path('book/<int:pk>/', views.book_detail, name='book_detail'),           # Book details
    path('add-to-cart/<int:book_id>/', views.add_to_cart, name='add_to_cart'),  # Add to cart
    path('cart/', views.view_cart, name='view_cart'),                        # Cart

    # Authentication
    path('register/', views.register, name='register'),                     # Register
    path('login/', LoginView.as_view(template_name='store/login.html'), name='login'),   # Login
    path('logout/', LogoutView.as_view(next_page='book_list'), name='logout'),            # Logout
    path('remove-from-cart/<int:book_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('place-order/', views.place_order, name='place_order'),
    path('update_cart/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('api/books/', views.get_books, name='get_books'),
]
