from django.shortcuts import render
from .models import Book

def book_list(request):
    # Query toàn bộ sách từ database (tương tự findAll() trong JPA)
    books = Book.objects.all()
    
    # Render ra file HTML kèm dữ liệu books
    return render(request, 'books/book_list.html', {'books': books})

def book_detail(request, book_id):
    # Lấy chi tiết sách theo ID (tương tự findById() trong JPA)
    book = Book.objects.get(id=book_id)
    
    # Render ra file HTML kèm dữ liệu book
    return render(request, 'books/book_detail.html', {'book': book}) 

def home(request):
    return render(request, 'books/home.html')


def search_books(request):
    query = request.GET.get('q')
    results = Book.objects.filter(title__icontains=query) if query else []
    return render(request, 'books/search_results.html', {'results': results, 'query': query})

def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        stock = request.POST.get('stock')
        
        # Tạo đối tượng Book mới và lưu vào database
        new_book = Book(title=title, author=author, price=price, stock=stock)
        new_book.save()
        
        return render(request, 'books/add_book_success.html', {'book': new_book})
    
    return render(request, 'books/add_book.html')

def edit_book(request, book_id):
    book = Book.objects.get(id=book_id)
    if request.method == 'POST':

        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = request.POST.get('price')
        book.stock = request.POST.get('stock')
        book.save()
        return render(request, 'books/edit_book_success.html', {'book': book})
    return render(request, 'books/edit_book.html', {'book': book})

def delete_book(request, book_id):
    book = Book.objects.get(id=book_id)
    book.delete()
    return render(request, 'books/delete_book_success.html', {'book_id': book_id})

# Additional views can be added here as needed