from django.db import models


class Category(models.Model):
    categoryname=models.CharField(max_length=100)

class Food(models.Model):
    foodname=models.CharField(max_length=100)
    foodprice=models.IntegerField()
    image=models.ImageField(upload_to='user')
    foodcategory=models.ForeignKey(Category,on_delete=models.CASCADE)
