
from rest_framework import serializers

# schema:Book

# fields:title,author,price,pages,category,language,year

class BookSerializer(serializers.Serializer):

    title = serializers.CharField()

    author = serializers.CharField()

    price = serializers.IntegerField()

    pages = serializers.IntegerField()

    category = serializers.CharField()

    language = serializers.CharField()

    year = serializers.CharField()
    