from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Customer
import json

@csrf_exempt
def register_api(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        Customer.objects.create(name=data['name'], email=data['email'], password=data['password'])
        return JsonResponse({'message': 'Created successfully'}, status=201)

def get_customer(request, pk):
    try:
        c = Customer.objects.get(pk=pk)
        return JsonResponse({'id': c.id, 'name': c.name, 'email': c.email})
    except Customer.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)