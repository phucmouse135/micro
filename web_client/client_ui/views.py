import requests
from django.shortcuts import render, redirect

# Định nghĩa địa chỉ các Service (đang chạy ở 3 terminal khác nhau)
BOOK_SERVICE_URL = "http://127.0.0.1:8002/api/books/"
CART_SERVICE_URL = "http://127.0.0.1:8003/api/cart/"
CUSTOMER_SERVICE_URL = "http://127.0.0.1:8001/api/customers/"

def home_page(request):
    # 1. Gọi API lấy danh sách sách từ Book Service
    try:
        response = requests.get(BOOK_SERVICE_URL)
        books = response.json() if response.status_code == 200 else []
    except:
        books = []
    
    # 2. Render Template với dữ liệu JSON vừa nhận
    return render(request, 'client_ui/home.html', {'books': books})

def cart_page(request):
    # Giả sử user_id = 1 (Hardcode demo)
    user_id = 1 
    try:
        # Gọi Cart Service để lấy dữ liệu giỏ hàng
        response = requests.get(f"{CART_SERVICE_URL}{user_id}/")
        cart_data = response.json() if response.status_code == 200 else {}
    except:
        cart_data = {}

    return render(request, 'client_ui/cart.html', {'cart': cart_data})

def add_to_cart_action(request, book_id):
    # Gọi API POST sang Cart Service
    user_id = 1
    payload = {"customer_id": user_id, "book_id": book_id}
    try:
        requests.post(f"{CART_SERVICE_URL}add/", json=payload)
    except:
        pass
    return redirect('cart_page')