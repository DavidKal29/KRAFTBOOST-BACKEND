from rest_framework.views import APIView
from .serializers import UserRegisterSerializer, UserLoginSerializer, UserForgotPasswordSerializer
from rest_framework.response import Response
from .models import User
from django.contrib.auth.hashers import make_password, check_password
from django.db.models import Q
from kraftboost.settings import FRONTEND_URL
from kraftboost.Brevo.MailSender import MailSender
import jwt
import os
from dotenv import load_dotenv
load_dotenv()

class RegisterApiView(APIView):
    def post(self,request):
        try:
            serializer = UserRegisterSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            name = request.data.get('name')
            lastname = request.data.get('lastname')
            username = request.data.get('username')
            email = request.data.get('email')
            password = request.data.get('password')

            hashed_password= make_password(password)

            if User.objects.filter(Q(email=email) | Q(username=username)).exists():
                return Response({'error':'El email o username introducidos ya están en uso'},status=409)

            User.objects.create(
                name=name,
                lastname=lastname,
                username=username,
                email=email,
                password=hashed_password,
                role='client'
            )

            return Response({'success':'Cuenta creada con éxito'},status=201)
        
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/register'},status=500)
            



class LoginApiView(APIView):
    def post(self,request):
        try:
            serializer = UserLoginSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            email = request.data.get('email')
            password = request.data.get('password')

            user_exists = User.objects.filter(email=email).first()

            if user_exists:

                password_equals = check_password(password, user_exists.password)

                if password_equals:
                    return Response({'success':'Sesión iniciada con éxito'},status=200)
                else:
                    return Response({'error':'No se han encontrado una cuenta con esas credenciales'},status=404)
                
            return Response({'error':'No se han encontrado una cuenta con esas credenciales'},status=404)

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/login'},status=500)
            


class ForgotPasswordApiView(APIView):
    def post(self,request):
        try:
            serializer = UserForgotPasswordSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            email = request.data.get('email')

            user_exists = User.objects.filter(email=email).first()

            if user_exists:

                token = jwt.encode(
                    payload={'email':user_exists.email},
                    key=os.getenv('JWT_SECRET_KEY_RESET_PASSWORD'),
                    algorithm='HS256'
                )

                User.objects.filter(email=email).update(recuperation_token=token)

                MailSender.reset_password_message(email,token,FRONTEND_URL)


                return Response({'success':'Email enviado con éxito'},status=200)
                
            return Response({'error':'El email introducido no está registrado'},status=404)

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/login'},status=500)
            




