from rest_framework import serializers
from .models import User, Product, Order, OrderItem

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields= (
            'name',
            'description',
            'price',
            'stock',
        )
        
        def validate_price(self,value):
            if value <= 0:
                raise serializers.ValidationError(
                    'Price must be greater than 0'
                )
            return value
        

class OrderItemSerializer(serializers.ModelSerializer):
    name = serializers.CharField(
        source='product.name'
        )
    description = serializers.CharField(
        source='product.description'
        )
    price = serializers.DecimalField(
        source='product.price',
        max_digits=10,
        decimal_places=2
        )
    quantity = serializers.IntegerField()
    
    class Meta:
        model = OrderItem
        fields = (
            'name',
            'description',
            'price',
            'quantity',
            'item_subtotal',
        )


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
      
    class Meta:
        model = Order 
        fields = (
            'order_id',
            'user',
            'created_at',
            'status',
            'items',
            'total_price'
        )
        

class ProductInfoSerializer(serializers.Serializer):
    products = ProductSerializer(many=True)
    count = serializers.IntegerField()
    max_price = serializers.FloatField()
    total_price = serializers.FloatField()
    