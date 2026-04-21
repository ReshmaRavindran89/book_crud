from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from store.models import Book
from store.serializers import BookSerializer


# Create your views here.



class BookCreateListView(APIView):

    def get(self,request,*args,**kwargs):

        qs = Book.objects.all()

        # qs => python native type (serilaization)

        serializer_instance = BookSerializer(qs,many=True)

        return Response(data=serializer_instance.data)
    

    def post(self,request,*args,**kwargs):

        form_data = request.data 

        # python native type => query set [deserialization]

        serializer_instance = BookSerializer(data = form_data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            Book.objects.create(**cleaned_data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        
        

