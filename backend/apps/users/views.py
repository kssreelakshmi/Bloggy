from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import LoginSerializer,SignupSerializer,UserProfileSerializer

# Create your views here.

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self,request):
        serializer = LoginSerializer(data = request.data)
        serializer.is_valid(raise_exception = True)
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)

        return Response({
            "access" : str(refresh.access_token),
            "refresh" :str(refresh),
        })
    
class SignupView(APIView):
    permission_classes = [AllowAny]

    def post(self,request):
        serializer = SignupSerializer(data = request.data)
        serializer.is_valid(raise_exception = True)
        user = serializer.save()

        return Response({'message' : 'User Registered Successfully'},
                        status = status.HTTP_201_CREATED)

class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]    

    def get(self,request):
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data)
    
    def put(self,request):
        serializer = UserProfileSerializer(request.user,data = request.data,partial=True)
        serializer.is_valid(raise_exception = True)
        serializer.save()
        return Response(serializer.data)
    

