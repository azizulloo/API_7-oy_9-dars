from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from rest_framework.permissions import IsAuthenticated,IsAdminUser,AllowAny

from .models import Car
from .serializers import CarSerializer


# Create your views here.

class CarApiView(APIView):
    def get_permissions(self):
            if self.request.method == "DELETE":
                return [IsAdminUser()]  
            return [AllowAny()]
    
    # GET
    def get(self, request:Request, pk: int=None):
        if not pk:
            cars=Car.objects.all()
            serializer=CarSerializer(cars, many=True)
            return Response(serializer.data)
        else:
            try:
                car=Car.objects.get(pk=pk)
                serializer=CarSerializer(car)
                return Response(serializer.data)
            except Exception as e:
                return Response({"message: Car not found"}, status=status.HTTP_404_NOT_FOUND)
            
        
    # POST  
    def post(self, request: Request):
        serializer = CarSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        car = serializer.save()
        return Response(CarSerializer(car).data, status=status.HTTP_201_CREATED)


    # PUT
    def put(self, request: Request, pk: int =None):
        if not pk:
            return Response({"message": f"Method {request.method} not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        try:
            car = Car.objects.get(pk=pk)
        except Car.DoesNotExist:
            return Response({"message": "Car not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CarSerializer(instance=car, data=request.data, partial=False)
        serializer.is_valid(raise_exception=True)
        car = serializer.save()
        return Response(CarSerializer(car).data)
    
    
    # PATCH
    def patch(self, request: Request, pk: int =None):
        if not pk:
            return Response({"message": f"Method {request.method} not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        try:
            car = Car.objects.get(pk=pk)
        except Car.DoesNotExist:
            return Response({"message": "Car not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CarSerializer(instance=car, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        car = serializer.save()
        return Response(CarSerializer(car).data)
    
    
    
    # DELETE
    def delete(self, request: Request, pk: int = None):
        if not pk:
            return Response(data={"message": "Method DELETE not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        else:
            try:
                product = Car.objects.get(pk=pk)
                product.delete()
                return Response(data={"message": "Product deleted successfully !!!"}, status=status.HTTP_204_NO_CONTENT)
            except Car.DoesNotExist:
                return Response(data={"message": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

            

