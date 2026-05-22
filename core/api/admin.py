from django.contrib import admin
from api.models import Order, OrderItem, User

class OrderItemInlines(admin.TabularInline):
    model = OrderItem
    
    
class OrderAdmin(admin.ModelAdmin):
    inlines = [
        OrderItemInlines
    ] 
    

admin.site.register(Order, OrderAdmin)
admin.site.register(User)

