from django.core.management.base import BaseCommand 
from api.models import User, Product, Order, OrderItem
from decimal import Decimal 
import random

class Command(BaseCommand):
    help = "Seed database with sample data"
        
    def handle(self,*args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Seed command is running...'))
        
        #Create or get a user 
        user = User.objects.filter(username='admin').first()
        
        if not user:
            user = User.objects.create_superuser(
                username= 'admin',
                email= 'admin@gmail.com',
                password = 'admin1234'
            )
            
        #Create Product
        products_data = [
        ("Laptop", "High performance laptop", "1200.00", 5),
        ("Phone", "Smartphone device", "800.00", 10),
        ("Headphones", "Wireless headphones", "150.00", 20),
        ]
        
        
        products = []
        
        for name, desc, price, stock in products_data:
            product = Product.objects.create(
                name=name,
                description=desc,
                price=Decimal(price),
                stock=stock
            )
            
            products.append(product)
            
        
        #Create the Order 
        for _ in range(3):
            order = Order.objects.create(user=user)
            
        
        #linking Product & Order 
        selected_product = random.sample(products, 2)
        
        for product in selected_product:
            quantity =  random.randint(1,3)
            
            OrderItem.objects.create(
                order=order,
                product=selected_product,
                quantity=quantity
            )
        
        self.stdout.write(self.style.SUCCESS("Database seeded successfully!"))
    