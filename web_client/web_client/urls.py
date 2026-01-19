from django.urls import path
from client_ui import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('cart/', views.cart_page, name='cart_page'),
    path('add-to-cart/<int:book_id>/', views.add_to_cart_action, name='add_to_cart_action'),
]