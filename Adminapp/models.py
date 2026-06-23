from django.db import models

# Create your models here.

class CategoryDb(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    description = models.CharField(max_length=100, null=True, blank=True)
    upload_image = models.ImageField(upload_to="Category", null=True, blank=True)

class ProductDb(models.Model):
    categoryname = models.CharField(max_length=100, null=True, blank=True)
    productname = models.CharField(max_length=100, null=True, blank=True)
    price = models.IntegerField(null=True, blank=True)
    description = models.CharField(max_length=100, null=True, blank=True)
    upload_image = models.ImageField(upload_to="Category", null=True, blank=True)