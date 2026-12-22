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


