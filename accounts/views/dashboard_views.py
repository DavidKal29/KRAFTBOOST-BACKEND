from rest_framework.views import APIView
from ..serializers import UserDataSerializer
from rest_framework.response import Response
from ..models import User
from ..auth_middleware import AuthMiddleware
from ..serializers import EditUserDataSerializer

class DashboardApiView(APIView):
    authentication_classes = [AuthMiddleware]
    def get(self,request):
        try:

            user = request.user

            if user:
                user_serializer = UserDataSerializer(user)

                return Response(
                    {
                        'success':'Usuario obtenido con éxito',
                        'user':user_serializer.data
                    },
                    status=200
                )
            else:
                return Response({'error':'No se han podido obtener los datos del usuario'},status=404)

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/dashboard'},status=500)


class EditUserDataApiView(APIView):
    authentication_classes = [AuthMiddleware]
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
                'name': validated_data.get('name'),
                'lastname': validated_data.get('lastname'),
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
    def delete(self,request):
        try:

            user = request.user

            User.objects.filter(id=user.id).delete()

            return Response({'success':'Cuenta borrada con éxito'})

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/dashboard'},status=500)

        