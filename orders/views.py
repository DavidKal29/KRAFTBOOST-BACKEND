from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.auth_middleware import AuthMiddleware
from products.models import Product
from .models import Order, OrderDetails
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from .utils import generate_number
from django.db.models import F
from rest_framework.exceptions import ValidationError
from .serializers import OrderSerializer, FullOrderSerializer, OrderDetailsSerializer
from kraftboost.settings import FRONTEND_URL
from kraftboost.Brevo.MailSender import MailSender
from accounts.permissions.is_client_role import IsClientRole

class CreateOrderApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsClientRole]
    def post(self,request):
        try:
            user = request.user

            if user.address == '' or user.city == '' or user.province == '' or user.door == None or user.postal_code == None or user.phone == None:
                raise ValidationError({'error': 'Debes rellenar todos los campos de la dirección de envío'})
            
            cart = request.data.get('cart')

            if not cart:
                return Response({'error':'No hay carrito'},status=404)

            with transaction.atomic():

                number = generate_number()

                order = Order.objects.create(
                    number=number,
                    total_price=0,
                    user=user,
                    name=f'{user.first_name} {user.last_name}',
                    address=user.address,
                    door=user.door,
                    phone=user.phone,
                    city=user.city,
                    province=user.province,
                    postal_code=user.postal_code,
                )

                total_price = 0
                
                for cartItem in cart:

                    if 'id' not in cartItem or 'quantity' not in cartItem:
                        raise ValidationError({'error': 'Formato de carrito inválido'})        
                    
                    try:
                        product = Product.objects.get(id=cartItem['id'])
                    except Product.DoesNotExist:
                        raise ValidationError({'error':'Asegurate de que en el carrito hayan productos válidos'})
                    
                    qty = cartItem['quantity']
                    detail_price = product.price * qty

                    if product.stock < qty:
                        raise ValidationError({'error':'No puedes comprar más stock del disponible'})
                    
                    OrderDetails.objects.create(
                        order=order,
                        product=product,
                        quantity=qty,
                        price=detail_price
                    )

                    Product.objects.filter(id=product.id).update(
                        stock=F('stock') - qty,
                        sales=F('sales') + qty
                    )

                    total_price += detail_price

                order.total_price = total_price
                order.save()

                MailSender.confirm_order(user,order,cart,FRONTEND_URL)

                return Response({'success':f'Pedido con número {order.number} creado con éxito'},status=201)


        except ValidationError as error:
            print(error)

            return Response(
                {'error': error.detail['error']},
                status=400
            )
     
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /orders/createOrder'},status=500)




class UserOrdersApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsClientRole]
    def get(self,request):
        try:
            user = request.user

            orders = Order.objects.all().filter(user_id=user.id).order_by('-created_at')

            ordersSerializer = OrderSerializer(orders, many=True)

            return Response({'orders':ordersSerializer.data}, status=200)

        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /orders/userOrders'},status=500)


class UserFullOrderApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsClientRole]
    def get(self,request,number):
        try:
            user = request.user

            order = Order.objects.get(user_id=user.id,number=number)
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

            return Response({'error':'Error interno en /orders/userFullOrder'},status=500)
        




class DeleteUserOrderApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes = [IsAuthenticated,IsClientRole]

    def delete(self, request, order_id):
        try:
            user = request.user

            order = Order.objects.get(user_id=user.id, id=order_id)

            order.delete()

            return Response({'success': 'Pedido eliminado con éxito'}, status=200)

        except Order.DoesNotExist:
            return Response({'error': 'Pedido no encontrado'}, status=404)

        except Exception as error:
            print(error)
            return Response({'error': 'Error interno en /orders/deleteUserOrder'}, status=500)