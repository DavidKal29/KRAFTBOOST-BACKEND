from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.auth_middleware import AuthMiddleware
from rest_framework.permissions import IsAuthenticated
from ..permissions.is_admin_role import IsAdminRole
from orders.models import Order, OrderDetails
from orders.serializers import OrderSerializer, FullOrderSerializer, OrderDetailsSerializer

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