from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.auth_middleware import AuthMiddleware
from rest_framework.permissions import IsAuthenticated
from .serializers import UserInfoSerializer
from accounts.models import User
        
class UsersApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated]

    def get(self,request):
        try:

            userInfo = User.objects.exclude(role__in=['admin','superadmin'])

            userInfoSerializer = UserInfoSerializer(userInfo, many=True)

            return Response({'users':userInfoSerializer.data}, status=200)
        
        except Exception as err:
            print(err)
            return Response({'error':'Error interno en la ruta /admin_system/users'}, status=500)
