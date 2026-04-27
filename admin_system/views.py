from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.auth_middleware import AuthMiddleware
from rest_framework.permissions import IsAuthenticated
from .serializers import UserInfoSerializer
from accounts.models import User
from accounts.serializers.dashboard_serializers import EditUserDataSerializer
from .is_admin_role import IsAdminRole
from orders.models import Order, OrderDetails
from orders.serializers import OrderSerializer, FullOrderSerializer, OrderDetailsSerializer
    
    
        
class UsersApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]

    def get(self,request):
        try:
            userInfo = User.objects.exclude(role__in=['admin','superadmin'])

            userInfoSerializer = UserInfoSerializer(userInfo, many=True)

            return Response({'users':userInfoSerializer.data}, status=200)
        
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
            
            userData = User.objects.get(id=int(user_id))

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
            
            user = User.objects.get(id=int(user_id))
            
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

            try:
                user = User.objects.get(id=user_id)
            except User.DoesNotExist:
                return Response({'error': 'Usuario no encontrado'}, status=404)

            user.delete()

            return Response({'success': 'Cuenta borrada con éxito'}, status=200)

        except Exception as error:
            print(error)
            return Response({'error': 'Error interno en /admin_system/deleteUser'}, status=500)
        

class OrdersApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]
    
    def get(self,request):
        try:

            orders = Order.objects.all().order_by('-created_at')

            ordersSerializer = OrderSerializer(orders, many=True)

            return Response({'orders':ordersSerializer.data}, status=200)
        
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /admin_system/orders'},status=500)
        

class ChangeStatusOrderApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]
    
    def post(self,request,order_id):
        try:
            if not str(order_id).isdigit():
                return Response({'error': 'ID inválido'}, status=400)

            new_status = request.data.get('new_status')

            if new_status not in ['pending','confirmed','sended','finished']:
                return Response({'error':'El nuevo estado debe ser válido'}, status=400)

            order = Order.objects.get(id=order_id)

            if new_status == order.status:
                return Response({'error':'El nuevo estado debe ser distinto al estado actual'}, status=400)

            order.status=new_status
            order.save()

            return Response({'success':'Estado actualizado con éxito'},status=200)
        

        except Order.DoesNotExist as error:
            print(error)
            return Response({'error':'No se ha encontrado a ningún pedido con ese id'}, status=404)

        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /admin_system/changeStatusOrder'},status=500)
        

class FullOrderApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]
    
    def get(self,request,number):
        try:
            order = Order.objects.get(number=number)
            
            orderSerializer = FullOrderSerializer(order)

            orderDetails = OrderDetails.objects.filter(order_id=order.id)

            orderDetailsSerializer = OrderDetailsSerializer(orderDetails, many=True)
            
            return Response(
                {
                    'order':orderSerializer.data, 
                    'orderDetails':orderDetailsSerializer.data
                }, 
                status=200
            )
                

        except Order.DoesNotExist as error:
            return Response({'error':'Pedido no encontrado'},status=404)

        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /admin_system/fullOrder'},status=500)


class DeleteOrderApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes = [IsAuthenticated,IsAdminRole]

    def delete(self, request, order_id):
        try:

            order = Order.objects.get(id=order_id)

            order.delete()

            return Response({'success': 'Pedido eliminado con éxito'}, status=200)

        except Order.DoesNotExist:
            return Response({'error': 'Pedido no encontrado'}, status=404)

        except Exception as error:
            print(error)
            return Response({'error': 'Error interno en /admin_system/deleteOrder'}, status=500)
        