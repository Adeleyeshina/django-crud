
import uuid
from django.urls import is_valid_path
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response


from api import serializer
from api.models import Product
from api.serializer import ProductSerializer
# Create your views here.

class ProductListCreate(APIView):
    def get (self, request) :
        try :
            products = Product.objects.all()
            serializer = ProductSerializer(products, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except :
            return Response({"message" : "Internal Server Error"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post (self, request) :
        try :
            serializer = ProductSerializer(data=request.data)
            if serializer.is_valid() :
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response((serializer.errors), status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"message": "Internal Server Error"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ProductDetail(APIView) :
    def get_product(self, pk) :
        try :
            product = Product.objects.get(pk=pk)
            return product
        except Product.DoesNotExist :
            return None

    def get (self, request, pk) :
        product = self.get_product(pk)
        if product is None :
            return Response({"message" : "Product does not exist"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put (self, request, pk) :
        product = self.get_product(pk)
        if product is None :
            return Response({"message" : "Product does not exist"}, status=status.HTTP_404_NOT_FOUND)

        try :
            serializer = ProductSerializer(product, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except :
            return Response({"message": "Internal Server Error"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete (self, request, pk) :
        product = self.get_product(pk)
        if product is None :
            return Response({"message" : "Product does not exist"}, status=status.HTTP_404_NOT_FOUND)
        try :
            product.delete()
            return Response({"message" : "Product deleted successfully"}, status=status.HTTP_200_OK)
        except :
                        return Response({"message": "Internal Server Error"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
