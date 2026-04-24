from .serializers import ProductSerializer, OrderSerializer, ProductInfoSerializer
from rest_framework.decorators import api_view
from rest_framework.views import Response
from .models import Product, Order, OrderItem
from django.shortcuts import get_object_or_404
from django.db.models import Max, F, Sum


@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def product_details(request, pk):
    product = get_object_or_404(Product,pk=pk)
    serializer = ProductSerializer(product)
    return Response(serializer.data)



@api_view(['GET'])
def order_list(request):
    orders = Order.objects.all()
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def product_info(request):
    products = Product.objects.all()
    
    data = {
        'products':products,
        'count': products.count(),
        'max_price': products.aggregate(max_price=Max('price'))['max_price'],
        'total_price': OrderItem.objects.aggregate(
            total=Sum(
                F("product__price") * F("quantity")
            )
        )['total']
    }
    
    serializer = ProductInfoSerializer(data)
    return Response(serializer.data)