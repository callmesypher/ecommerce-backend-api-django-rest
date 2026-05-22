from rest_framework import serializers
from api.models import Product, Order, OrderItem
from django.db import transaction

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


class OrderCreateSerializer(serializers.ModelSerializer):
    class OrderItemSerializer(serializers.ModelSerializer):
        class Meta:
            model = OrderItem
            fields = ('product', 'quantity')
            
    order_id = serializers.UUIDField(read_only=True)
    items = OrderItemSerializer(many=True, required=False)
    
    
    def update(self, instance,  validated_data):
        orderitem_data = validated_data.pop('items')
        
        with transaction.atomic():
            instance = super().update(instance, validated_data)
            if orderitem_data is not None:
                # Delete existing order items
                instance.items.all().delete()
            
            # Create new order items
            for item in orderitem_data:
                OrderItem.objects.create(order=instance, **item)
                
        return instance
            
    
               
    def create(self, validated_data):
        orderitem_data = validated_data.pop('items')
        
        with transaction.atomic():
            order = Order.objects.create(**validated_data)
                    
            for item in orderitem_data:
                OrderItem.objects.create(order=order, **item)
            return order
            
    class Meta:
        model =  Order
        fields = (
            'order_id',
            'user',
            'status',
            'items',
        )
        extra_kwargs = {
            'user': {'read_only': True}
        }
        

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
    