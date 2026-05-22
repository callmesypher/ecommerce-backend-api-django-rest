from django.db.models import Max
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import action
from rest_framework import filters, generics, viewsets
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from api.filter import InstockFilterBackend, OrderFilter, ProductFilter
from api.models import Order, Product
from api.serializers import (OrderSerializer, ProductInfoSerializer,
                             ProductSerializer, OrderCreateSerializer)


 
class ProductListApiView(generics.ListCreateAPIView):
    queryset = Product.objects.order_by('pk')
    serializer_class = ProductSerializer
    filterset_class = ProductFilter
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter, 
        filters.OrderingFilter,
        InstockFilterBackend,
        ]
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'name', 'stock']
    

    def get_permissions(self):
        if self.request.method == 'POST':
             self.permission_classes = [IsAdminUser]
        else:
             self.permission_classes = [AllowAny]
        return super().get_permissions()
    
    

class ProductDetailApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_url_kwarg = 'product_id'
    
    
    def get_permissions(self):
        if self.request.method in ['POST', 'PUT', 'PATCH', 'DELETE']:
             self.permission_classes = [IsAdminUser]
        else:
            self.permission_classes = [AllowAny]
        return super().get_permissions()




class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.prefetch_related('items__product')
    serializer_class = OrderSerializer
    pagination_class = None
    filterset_class = OrderFilter
    filter_backends = [DjangoFilterBackend]
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return OrderCreateSerializer    
        return super().get_serializer_class()

    
    def get_queryset(self):
        qs  = super().get_queryset()
        if not self.request.user.is_staff:
            qs = qs.filter(user=self.request.user)
        return qs
    
    

class ProductInfoAPIView(APIView):
    def get(self,request):
        products = Product.objects.all()
        data = {
            'products':products,
            'count': products.count(),
            'max_price': products.aggregate(max_price=Max('price'))['max_price'],
        }
        serializer = ProductInfoSerializer(data)
        return Response(serializer.data)
    permission_classes = [IsAdminUser]
