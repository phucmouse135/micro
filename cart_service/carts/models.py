from django.db import models

class Cart(models.Model):
    customer_id = models.IntegerField() # Chỉ lưu ID
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: db_table = 'carts'

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    book_id = models.IntegerField()     # Chỉ lưu ID
    quantity = models.IntegerField(default=1)
    class Meta: db_table = 'cart_items'