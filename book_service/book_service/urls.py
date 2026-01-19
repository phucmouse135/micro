"""
URL configuration for book_service project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/list/', 'books.views.book_list', name='book_list'),
    path('books/<int:book_id>/', 'books.views.book_detail', name='book_detail'),
    path('', 'books.views.home', name='home'),
    path('books/search/', 'books.views.search_books', name='search_books'),
    path('books/add/', 'books.views.add_book', name='add_book'),
    path('books/edit/<int:book_id>/', 'books.views.edit_book', name='edit_book'),
    path('books/delete/<int:book_id>/', 'books.views.delete_book', name='delete_book'),
    
]
