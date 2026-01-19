from django.urls import path
from customers.views import register_api, get_customer

urlpatterns = [
    path('api/customers/register/', register_api),
    path('api/customers/<int:pk>/', get_customer),
]