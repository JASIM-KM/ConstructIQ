from django.contrib import admin

# Register your models here.
from AdminApp.models import HouseCategory, ProductCategory, Products, HouseFeature

admin.site.register(HouseCategory)
admin.site.register(ProductCategory)
admin.site.register(Products)
admin.site.register(HouseFeature)
