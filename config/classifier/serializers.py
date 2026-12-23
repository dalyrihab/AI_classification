from rest_framework import serializers
class FruitImageSerializer(serializers.Serializer):
    image=serializers.ImageField()
    