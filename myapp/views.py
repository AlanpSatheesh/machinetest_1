from django.shortcuts import render


from .models import Category,Food
from .serializers import CategorySerializer,FoodSerializer


from rest_framework.response import Response
from rest_framework.decorators import api_view


@api_view(['GET'])
def allfood(request):
    food_data=Food.objects.all()
    foodserializer_obj=FoodSerializer(food_data,many=True)
    json_data=foodserializer_obj.data
    return Response(json_data)


@api_view(['POST'])
def addfood(request):
    print(request.data)
    foodserializer_obj=FoodSerializer(data=request.data)
    if foodserializer_obj.is_valid():
         foodserializer_obj.save()
         return Response("food added")
    return Response(foodserializer_obj.errors)


@api_view(['GET'])
def singlefood(request,id):
    food_data=Food.objects.get(id=id)
    foodserializer_obj=FoodSerializer(food_data,many=True)
    json_data=foodserializer_obj.data
    return Response(json_data)


@api_view(['PUT'])
def updatefood(request,id):
    food_data=Food.objects.get(id=id)
    foodserializer_obj=FoodSerializer(data=request.data,instance=food_data,partial=True)
    if foodserializer_obj.is_valid():
        foodserializer_obj.save()
        return Response("food added")
    return Response(foodserializer_obj.errors)




@api_view(['POST'])
def deletefood(request,id):
    food_data=Food.objects.get(id=id)
    food_data.delete()
    return Response("deleted")



@api_view(['GET'])
def allcategory(request):
    category_data=Category.objects.all()
    category_obj=CategorySerializer(category_data,many=True)
    return Response(category_obj.data)


@api_view(['POST'])
def addcategory(request):
    print(request.data)
    categoryserializer_obj=CategorySerializer(data=request.data)
    if categoryserializer_obj.is_valid():
         categoryserializer_obj.save()
         return Response("category added")
    return Response(categoryserializer_obj.errors)



@api_view(['POST'])
def deletecategory(request,id):
    c_data=Category.objects.get(id=id)
    c_data.delete()
    return Response("deleted")

