from rest_framework.views import APIView
from ..serializers.dashboard_serializers import UserDataSerializer,EditUserDataSerializer, EditUserAddressSerializer
from rest_framework.response import Response
from ..models import User
from ..auth_middleware import AuthMiddleware
from rest_framework.permissions import IsAuthenticated
from kraftboost.settings import COOKIE_SAMESITE
from ..permissions.is_client_role import IsClientRole

class DashboardApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated]
    def get(self,request):
        try:

            user = request.user

            user_serializer = UserDataSerializer(user)

            return Response(
                {
                    'success':'Usuario obtenido con éxito',
                    'user':user_serializer.data
                },
                status=200
            )
            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/dashboard'},status=500)


class LogoutApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated]
    def get(self,request):
        try:

            response = Response({'success':'Sesión cerrada con éxito'},status=200)

            response.delete_cookie(
                'session_token',
                path='/',
                samesite=COOKIE_SAMESITE
            )

            return response
            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/logout'},status=500)


class EditUserDataApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated]
    def post(self,request):
        try:
            serializer = EditUserDataSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            validated_data = serializer.validated_data
            
            user = request.user

            new_data = {
                'first_name': validated_data.get('first_name'),
                'last_name': validated_data.get('last_name'),
                'email': validated_data.get('email'),
                'username': validated_data.get('username')
            }

            changed = False

            for key, value in new_data.items():
                if getattr(user, key) != value:
                    changed = True
                    break

            if not changed:
                return Response({"error": "Al menos un campo debe ser distinto para actualizar"}, status=400)

            User.objects.filter(id=user.id).update(**new_data)

            return Response({'success':'Datos cambiados con éxito'}, status=200)

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/editUserData'},status=500)
        

class DeleteUserApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated]
    def delete(self,request):
        try:

            user = request.user

            User.objects.filter(id=user.id).delete()

            return Response({'success':'Cuenta borrada con éxito'})

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/deleteUser'},status=500)
        


class EditUserAddressApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsClientRole]
    def post(self,request):
        try:
            serializer = EditUserAddressSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            validated_data = serializer.validated_data
            
            user = request.user

            new_data = {
                'address': validated_data.get('address'),
                'city': validated_data.get('city'),
                'postal_code': validated_data.get('postal_code'),
                'province': validated_data.get('province'),
                'door': validated_data.get('door'),
                'phone': validated_data.get('phone'),
            }

            changed = False

            for key, value in new_data.items():
                if getattr(user, key) != value:
                    changed = True
                    break

            if not changed:
                return Response({"error": "Al menos un campo debe ser distinto para actualizar"}, status=400)

            User.objects.filter(id=user.id).update(**new_data)

            return Response({'success':'Datos cambiados con éxito'}, status=200)

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/editUserAddress'},status=500)
        

class DeleteAddressApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsClientRole]
    def delete(self,request):
        try:

            user = request.user

            if user.address == '' and user.city == '' and user.province == '' and user.door == None and user.postal_code == None and user.phone == None:
                return Response({'error':'La dirección ya está borrada'}, status=400)


            User.objects.filter(id=user.id).update(
                address='',
                city='',
                province='',
                door=None,
                postal_code=None,
                phone=None
            )

            return Response({'success':'Dirección borrada con éxito'}, status=200)

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/deleteAddress'},status=500)