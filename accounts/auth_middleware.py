from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
import jwt
from dotenv import load_dotenv
import os
from .models import User
load_dotenv()


class AuthMiddleware(BaseAuthentication):

    def authenticate(self, request):
        
        try:
            auth_header = request.headers.get('Authorization')

            if not auth_header:
                return None
                
            token = auth_header.split(' ')[1]

            decoded = jwt.decode(token,os.getenv('JWT_SECRET_KEY_SESSION'),algorithms=['HS256'])

            user_id = decoded['user_id']

            user = User.objects.get(id=user_id)

            request.user = user

        except jwt.ExpiredSignatureError as error:
            print(error)
            raise AuthenticationFailed('Sesión expirada, inicia sesión de nuevo para acceder')
        
        except User.DoesNotExist as error:
            print(error)
            raise AuthenticationFailed('La cuenta con la que se intenta acceder no existe')

        except Exception as error:
            print(error)
            raise AuthenticationFailed('Necesitas iniciar sesión para acceder aquí')
        
        return (user, token)



        




