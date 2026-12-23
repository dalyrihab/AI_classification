from django.shortcuts import render
from rest_framework.decorators import api_view 
from rest_framework.response import Response
from .serializers import FruitImageSerializer
from .ml import predict_fruit
@api_view(["POST"])
def predict_view(request):
    serializer=FruitImageSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors,status=400)
    image=serializer.validated_data["image"]
    try:
        resultat=predict_fruit(image.read())
    except ValueError:
        return Response({"erreur":"image illisible"},status=400)
    
    return Response(resultat,status=200)