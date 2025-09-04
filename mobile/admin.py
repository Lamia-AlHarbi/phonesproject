from django.contrib import admin
from .models import Category,Products
# Register your models here.
@admin.register(Category)
class categoryAdmin(admin.ModelAdmin):
    list_display=("id","name","description","icons")

@admin.register(Products)
class productsAdmin(admin.ModelAdmin):
    list_display=("id","name","brand","price","storge","color","image","category")