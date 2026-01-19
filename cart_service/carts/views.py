from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Cart, CartItem
from .services import get_book_info
import json

@csrf_exempt
def add_to_cart(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        customer_id = data.get('customer_id')
        book_id = data.get('book_id')
        
        cart, _ = Cart.objects.get_or_create(customer_id=customer_id)
        item, created = CartItem.objects.get_or_create(cart=cart, book_id=book_id)
        if not created:
            item.quantity += 1
        item.save()
        return JsonResponse({'message': 'Added'})

def view_cart(request, customer_id):
    try:
        cart = Cart.objects.get(customer_id=customer_id)
        items = []
        grand_total = 0
        for item in cart.items.all():
            book_data = get_book_info(item.book_id)
            if book_data:
                total_price = book_data['price'] * item.quantity
                grand_total += total_price
                items.append({
                    'book': {
                        'id': item.book_id,
                        'title': book_data.get('title', ''),
                        'author': book_data.get('author', ''),
                        'price': book_data.get('price', 0),
                    },
                    'quantity': item.quantity,
                    'total_price': total_price
                })
            else:
                items.append({
                    'book': {
                        'id': item.book_id,
                        'title': 'Không tìm thấy',
                        'author': '',
                        'price': 0,
                    },
                    'quantity': item.quantity,
                    'total_price': 0
                })
        context = {
            'customer_id': customer_id,
            'items': items,
            'grand_total': grand_total
        }
        return render(request, 'cart/view_cart.html', context)
    except Cart.DoesNotExist:
        return render(request, 'cart/view_cart.html', {'items': [], 'grand_total': 0, 'customer_id': customer_id})