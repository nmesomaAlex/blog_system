from rest_framework import status
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializer import LoginSerializer,RegisterSerializer
from rest_framework_simplejwt.views import TokenRefreshView as SimpleJWTView



class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "User registered successfully",
                "data": serializer.data
            }, status=201)

        return Response({
            "errors": serializer.errors
        }, status=400)



class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():
            return Response({
                'message': 'Login Successful',
                'data': serializer.validated_data
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class RefreshTokenView(SimpleJWTView):
    pass