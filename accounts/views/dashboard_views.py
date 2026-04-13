from rest_framework.views import APIView
from ..serializers import UserDataSerializer
from rest_framework.response import Response
from ..models import User
from ..auth_middleware import AuthMiddleware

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
        