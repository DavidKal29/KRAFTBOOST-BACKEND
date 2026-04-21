from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.auth_middleware import AuthMiddleware
from products.models import Product
from .models import Order, OrderDetails
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from .utils import generate_number
from django.db.models import F


class CreateOrderApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated]
    def post(self,request):
        try:
            user = request.user

            if user.address == '' or user.city == '' or user.province == '' or user.door == None or user.postal_code == None or user.phone == None:
                return Response({'error':'Debes rellenar todos los campos de la dirección de envío'}, status=400)
            
            cart = request.data.get('cart')
            total_price = request.data.get('total_price')

            with transaction.atomic():

                number = generate_number()

                order = Order.objects.create(
                    number=number,
                    total_price=total_price,
                    user=user,
                    name=f'{user.first_name} {user.last_name}',
                    address=user.address,
                    door=user.door,
                    phone=user.phone,
                    city=user.city,
                    province=user.province,
                    postal_code=user.postal_code,
                )

                for cartItem in cart:
                    product = Product.objects.filter(id=cartItem['id']).first()

                    if not product:
                        raise ValueError('Producto no existente en la base de datos')
                    
                    OrderDetails.objects.create(
                        order=order,
                        product=product,
                        quantity=cartItem['quantity'],
                        price=cartItem['price']
                    )

                    Product.objects.filter(id=product.id).update(
                        stock=F('stock') - cartItem['quantity'],
                        sales=F('sales') + cartItem['quantity']
                    )

                return Response({'success':f'Pedido con número {order.number} creado con éxito'},status=201)
     
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /orders/createOrder'},status=500)


