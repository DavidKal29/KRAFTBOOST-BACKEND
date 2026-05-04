from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.auth_middleware import AuthMiddleware
from rest_framework.permissions import IsAuthenticated
from accounts.serializers.dashboard_serializers import UserInfoSerializer
from accounts.models import User
from accounts.serializers.dashboard_serializers import EditUserDataSerializer
from ..permissions.is_admin_role import IsAdminRole
from ..permissions.is_superadmin_role import IsSuperAdminRole
from ..serializers import CreateNewUserSerializer
from django.db.models import Q

class UsersApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]

    def get(self,request):
        try:
            excluded_roles = ['superadmin']

            if request.user.role == 'admin':
                excluded_roles.append('admin')

            usersInfo = User.objects.exclude(role__in=excluded_roles).order_by('-date_joined')

            usersInfoSerializer = UserInfoSerializer(usersInfo, many=True)

            return Response({'users':usersInfoSerializer.data}, status=200)
        
        except Exception as err:
            print(err)
            return Response({'error':'Error interno en la ruta /admin_system/users'}, status=500)
        

class UserDataApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]

    def get(self,request,user_id):
        try:
            if not user_id.isdigit():
                return Response({'error': 'ID inválido'}, status=400)
            
            excluded_roles = ['superadmin']

            if request.user.role == 'admin':
                excluded_roles.append('admin')
            
            userData = User.objects.exclude(role__in=excluded_roles).order_by('-created_at').get(id=int(user_id))

            userInfoSerializer = UserInfoSerializer(userData)

            return Response({'userData':userInfoSerializer.data}, status=200)
        
        except User.DoesNotExist as error:
            print(error)
            return Response({'error':'No se ha encontrado a ningún usuario con ese id'}, status=404)

        except Exception as err:
            print(err)
            return Response({'error':'Error interno en la ruta /admin_system/userData'}, status=500)


class EditUserDataApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]
    
    def post(self,request,user_id):
        try:
            if not user_id.isdigit():
                return Response({'error': 'ID inválido'}, status=400)
    
            serializer = EditUserDataSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            validated_data = serializer.validated_data

            excluded_roles = ['superadmin']

            if request.user.role == 'admin':
                excluded_roles.append('admin')
            
            user = User.objects.exclude(role__in=excluded_roles).get(id=int(user_id))
            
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

            User.objects.filter(id=user_id).update(**new_data)

            return Response({'success':'Datos cambiados con éxito'}, status=200)
        
        except User.DoesNotExist as error:
            print(error)
            return Response({'error':'No se ha encontrado a ningún usuario con ese id'}, status=404)
            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /admin_system/editUserData'},status=500)
        

class DeleteUserApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes = [IsAuthenticated,IsAdminRole]

    def delete(self, request, user_id):
        try:

            if not str(user_id).isdigit():
                return Response({'error': 'ID inválido'}, status=400)
            
            excluded_roles = ['superadmin']

            if request.user.role == 'admin':
                excluded_roles.append('admin')

            user = User.objects.exclude(role__in=excluded_roles).get(id=user_id)

            user.delete()

            return Response({'success': 'Cuenta borrada con éxito'}, status=200)
        
        except User.DoesNotExist:
            return Response({'error': 'Usuario no encontrado'}, status=404)

        except Exception as error:
            print(error)
            return Response({'error': 'Error interno en /admin_system/deleteUser'}, status=500)
        


class CreateNewUserApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsSuperAdminRole]

    def post(self,request):
        try: 

            serializer = CreateNewUserSerializer(data=request.data)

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
            role = validated_data.get('role')

            if User.objects.filter(Q(email=email) | Q(username=username)).exists():
                return Response({'error':'El email o username introducidos ya están en uso'},status=409)

            user = User.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                password=password,
                role=role
            )

            return Response({'success':'Usuario creado con éxito', 'user_id':user.id},status=201)
        
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /admin_system/createNewUser'},status=500)
        



class ChangeRoleUserApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsSuperAdminRole]
    
    def post(self,request,user_id):
        try:

            if not str(user_id).isdigit():
                return Response({'error': 'ID inválido'}, status=400)

            new_role = request.data.get('new_role')

            if new_role not in ['admin','client']:
                return Response({'error':'El nuevo rol debe ser válido'}, status=400)

            user = User.objects.get(id=user_id)

            if new_role == user.role:
                return Response({'error':'El nuevo rol debe ser distinto al rol actual'}, status=400)

            user.role = new_role
            user.save()

            return Response({'success':'Rol actualizado con éxito'},status=200)
        

        except User.DoesNotExist as error:
            print(error)
            return Response({'error':'No se ha encontrado a ningún usuario con ese id'}, status=404)

        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /admin_system/changeRoleUser'},status=500)
            
