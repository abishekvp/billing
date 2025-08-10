from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=64)

class Products(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=64)
    price = models.IntegerField()
    quantity = models.IntegerField()

class Orders(models.Model):
    product = models.ForeignKey(Products, on_delete=models.PROTECT)
    quantity = models.IntegerField()
    price = models.IntegerField()
    contact = models.CharField(max_length=64, null=True)
    created_at = models.DateTimeField(auto_now_add=True)