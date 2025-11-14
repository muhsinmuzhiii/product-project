from django.db import models

# Create your models here.


class Product(models.Model):
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    cost = models.IntegerField()
    count = models.IntegerField()



