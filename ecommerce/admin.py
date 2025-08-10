from django.contrib import admin
from .models import Product, Category, Order

# Register your models here.
class ProductAdmin(admin. ModelAdmin):
    list_display=('name', 'price', 'in_stock', 'category')
    list_filter=('in_stock', 'category')
    search_fields=('name',)

class ProductInline(admin.TabularInline):
    model=Order.products.through
    extra=1

class OrderAdmin(admin.ModelAdmin):
    list_display=('id', 'ordered_at')
    inlines = [ProductInline]

admin.site.register(Product, ProductAdmin)
admin.site.register(Category)
admin.site.register(Order, OrderAdmin)
