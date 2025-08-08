from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages  # if you want to show feedback to user
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .forms import CheckoutForm
def book_list(request):
    books = Book.objects.all()
    return render(request, 'store/book_list.html', {'books': books})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'store/book_detail.html', {'book': book})


def add_to_cart(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    cart = request.session.get('cart', {})

    if str(book_id) in cart:
        cart[str(book_id)] += 1
    else:
        cart[str(book_id)] = 1

    request.session['cart'] = cart
    return redirect('book_list')


@login_required
def view_cart(request):
    cart = request.session.get('cart', {})
    books = Book.objects.filter(id__in=cart.keys())
    cart_items = []

    total = 0
    for book in books:
        quantity = cart[str(book.id)]
        subtotal = book.price * quantity
        total += subtotal
        cart_items.append({
            'book': book,
            'quantity': quantity,
            'subtotal': subtotal
        })

    context = {
        'cart_items': cart_items,
        'total': total
    }
    return render(request, 'store/cart.html', context)
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('book_list')
    else:
        form = UserCreationForm()
    return render(request, 'store/register.html', {'form': form})
def logout_view(request):
    logout(request)
    return redirect('book_list')
@login_required
def book_list(request):
    books = Book.objects.all()
    return render(request, 'store/book_list.html', {'books': books})

def remove_from_cart(request, book_id):
    cart = request.session.get('cart', {})
    if str(book_id) in cart:
        del cart[str(book_id)]
        request.session['cart'] = cart
        messages.success(request, "Book removed from cart.")
    return redirect('view_cart')

@login_required
def place_order(request):
    # You can expand this to save order data in database
    request.session['cart'] = {}  # Clear cart
    messages.success(request, "Your order has been placed successfully!")
    return redirect('book_list')
def update_cart(request):
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        for key, value in request.POST.items():
            if key.startswith('quantities_'):
                book_id = key.split('_')[1]
                try:
                    quantity = int(value)
                    if quantity > 0:
                        cart[book_id] = quantity
                    else:
                        cart.pop(book_id, None)
                except ValueError:
                    continue  # Skip invalid input
        request.session['cart'] = cart
        messages.success(request, "Cart updated successfully.")
    return redirect('view_cart')
def checkout(request):
    return render(request, 'checkout.html')  # You'll create this file nextfrom django.views.decorators.http import require_POST

@require_POST
def update_cart(request):
    cart = request.session.get('cart', {})
    for key in request.POST:
        if key.startswith('quantities_'):
            book_id = key.split('_')[1]
            try:
                quantity = int(request.POST[key])
                if quantity > 0:
                    cart[book_id] = quantity
                else:
                    del cart[book_id]
            except (ValueError, KeyError):
                pass
    request.session['cart'] = cart
    messages.success(request, "Cart updated successfully.")
    return redirect('view_cart')
def checkout(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0

    # update quantities if posted
    if request.method == 'POST':
        for key, value in request.POST.items():
            if key.startswith('quantities_'):
                book_id = int(key.split('_')[1])
                qty = int(value)
                cart[str(book_id)] = qty
        request.session['cart'] = cart

    for book_id, quantity in cart.items():
        book = Book.objects.get(pk=book_id)
        subtotal = book.price * quantity
        total += subtotal
        cart_items.append({'book': book, 'quantity': quantity, 'subtotal': subtotal})

    if request.method == 'POST' and 'name' in request.POST:
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Save order logic here
            return redirect('book_list')  # Or show confirmation
    else:
        form = CheckoutForm()

    return render(request, 'store/checkout.html', {'form': form, 'cart_items': cart_items, 'total': total})
# 📌 REST Framework imports
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth import authenticate, logout as django_logout
from .serializers import BookSerializer  # We'll create this file below

@api_view(['GET'])
def get_books(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_book_details(request, pk):
    try:
        book = Book.objects.get(pk=pk)
        serializer = BookSerializer(book)
        return Response(serializer.data)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=404)

@api_view(['POST'])
def api_register(request):
    username = request.data.get('username')
    password = request.data.get('password')
    if username and password:
        User.objects.create_user(username=username, password=password)
        return Response({"message": "User created"})
    return Response({"error": "Username and password required"}, status=400)

@api_view(['POST'])
def api_login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(request, username=username, password=password)
    if user:
        login(request, user)
        return Response({"message": "Login successful"})
    return Response({"error": "Invalid credentials"}, status=401)

@api_view(['POST'])
def api_logout(request):
    django_logout(request)
    return Response({"message": "Logged out"})
