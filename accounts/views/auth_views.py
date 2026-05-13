from rest_framework.views import APIView
from ..serializers.auth_serializers import UserRegisterSerializer, UserLoginSerializer, UserForgotPasswordSerializer, UserChangePasswordSerializer
from rest_framework.response import Response
from ..models import User
from django.contrib.auth.hashers import make_password, check_password
from django.db.models import Q
from kraftboost.settings import FRONTEND_URL
from kraftboost.Brevo.MailSender import MailSender
import jwt
import os
from datetime import datetime,timedelta,timezone
from dotenv import load_dotenv
from kraftboost.settings import COOKIE_HTTPONLY, COOKIE_SAMESITE, COOKIE_SECURE
from ..permissions.is_not_authenticated import IsNotAuthenticated
load_dotenv()

class RegisterApiView(APIView):
    permission_classes = [IsNotAuthenticated]
    def post(self,request):
        try:
            serializer = UserRegisterSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)

            validated_data = serializer.validated_data
            
            first_name = validated_data.get('first_name')
            last_name = validated_data.get('last_name')
            username = validated_data.get('username')
            email = validated_data.get('email')
            password = validated_data.get('password')

            if User.objects.filter(Q(email=email) | Q(username=username)).exists():
                return Response({'error':'El email o username introducidos ya están en uso'},status=409)

            new_user = User.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                password=password,
                role='client'
            )

            session_token = jwt.encode(
                payload={
                        'user_id':new_user.id, 
                        'exp':datetime.now(timezone.utc) + timedelta(hours=1)
                    },
                key=os.getenv('JWT_SECRET_KEY_SESSION'),
                algorithm='HS256'
            )

            response = Response({'success':'Cuenta creada con éxito'},status=201)

            response.set_cookie(
                'session_token',
                session_token,
                httponly=COOKIE_HTTPONLY,
                secure=COOKIE_SECURE,
                samesite=COOKIE_SAMESITE,
                path='/',
                max_age=36000
            )

            return response
        
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/register'},status=500)
            



class LoginApiView(APIView):
    permission_classes = [IsNotAuthenticated]
    def post(self,request):
        try:
            serializer = UserLoginSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            validated_data = serializer.validated_data
            
            email = validated_data.get('email')
            password = validated_data.get('password')

            user_exists = User.objects.filter(email=email).first()

            if user_exists:

                if user_exists.check_password(password):

                    session_token = jwt.encode(
                        payload={
                            'user_id':user_exists.id, 
                            'exp':datetime.now(timezone.utc) + timedelta(hours=1)
                        },
                        key=os.getenv('JWT_SECRET_KEY_SESSION'),
                        algorithm='HS256'
                    )

                    
                    response = Response({'success':'Sesión iniciada con éxito'},status=200)
                    
                    response.set_cookie(
                        'session_token',
                        session_token,
                        httponly=COOKIE_HTTPONLY,
                        secure=COOKIE_SECURE,
                        samesite=COOKIE_SAMESITE,
                        path='/',
                        max_age=36000
                    )

                    return response
                
                else:
                    return Response({'error':'No se han encontrado una cuenta con esas credenciales'},status=404)
                
            return Response({'error':'No se han encontrado una cuenta con esas credenciales'},status=404)

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/login'},status=500)
            


class ForgotPasswordApiView(APIView):
    permission_classes = [IsNotAuthenticated]
    def post(self,request):
        try:
            serializer = UserForgotPasswordSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            validated_data = serializer.validated_data
            
            email = validated_data.get('email')

            user_exists = User.objects.filter(email=email).first()

            if user_exists:

                token = jwt.encode(
                    payload={
                        'email':user_exists.email, 
                        'exp':datetime.now(timezone.utc) + timedelta(minutes=1)
                    },
                    key=os.getenv('JWT_SECRET_KEY_RESET_PASSWORD'),
                    algorithm='HS256'
                )

                User.objects.filter(email=email).update(recuperation_token=token)

                MailSender.reset_password_message(email,token,FRONTEND_URL)


                return Response({'success':'Email enviado con éxito'},status=200)
                
            return Response({'error':'El email introducido no está registrado'},status=404)

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/forgotPassword'},status=500)
        

class ChangePasswordApiView(APIView):
    permission_classes = [IsNotAuthenticated]
    def post(self,request,token):
        try:
            serializer = UserChangePasswordSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            validated_data = serializer.validated_data
            
            decoded = jwt.decode(
                token,
                key=os.getenv('JWT_SECRET_KEY_RESET_PASSWORD'),
                algorithms=['HS256']
            )

            email = decoded['email']

            user_exists = User.objects.filter(email=email).first()

            if not user_exists:
                return Response({'error':'No se ha podido conectar con tu cuenta para realizar el cambio'}, status=404)
            
            if not user_exists.recuperation_token or user_exists.recuperation_token != token:
                return Response({'error':'Enlace de recuperación expirado'}, status=400)
                
            password = validated_data.get('password')

            if user_exists.check_password(password):
                return Response({'error':'La contraseña no puede ser igual a la anterior'}, status=400)
            

            user_exists.set_password(password)
            user_exists.recuperation_token = ''
            user_exists.save()

            MailSender.password_changed(email)

            return Response({'success':'Contraseña cambiada con éxito'}, status=200)

        except jwt.DecodeError as error:
            print(error)
            return Response({'error':'Enlace de recuperación erróneo'},status=400)

        except jwt.ExpiredSignatureError as error:
            print(error)
            return Response({'error':'Enlace de recuperación expirado'},status=400)
            
        except Exception as error:
            print(error)
            return Response({'error':'Error interno en /accounts/ChangePassword'},status=500)
            
            




