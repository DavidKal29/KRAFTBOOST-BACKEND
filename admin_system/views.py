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
from products.constants import prices, categories
from products.utils import filter_search_products,process_search
from products.models import Product, Brand, Category
from products.serializers import ProductInfoSerializer, CategorySerializer, BrandSerializer, EditProductDataSerializer
    
    
        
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
        

class ProductsApiView(APIView):
    def get(self,request):
        try:
            import math 
            
            try:
                page = int(request.GET.get('page',"1"))

                if page < 1:
                    return Response({'error':'El número de página debe ser mínimo 1'}, status=400)

            except ValueError:
                return Response({'error':'El número de página debe ser un entero'}, status=400)

            limit = 12
            offset = 12 * (int(page) - 1)

            filters = {}

            order = request.GET.get('order','created_at')
            
            if order != 'created_at' and order != 'sales':
                order = 'created_at'

            try:
                category_id = int(request.GET.get('category_id',0))
                brand_id = int(request.GET.get('brand_id',0))

                if category_id >= 1:
                    filters['category_id'] = category_id
                
                if brand_id >= 1:
                    filters['brand_id'] = brand_id
            except ValueError:
                return Response({'error':'category_id y brand_id deben ser números enteros'},status=400)
            
            price = request.GET.get('price',0)

            if price not in prices.keys() and price != 0:
                return Response(
                    {'error':'El precio no está dentro del rango de precios estipulado por la API (/prices)'}, 
                    status=400
                )
            
            elif price in prices.keys():
                min_price = float(price.split('-')[0])
                max_price = float(price.split('-')[1])

                filters['price__gte'] = min_price
                filters['price__lte'] = max_price

            queryset = Product.objects.filter(**filters).order_by('-' + order, '-id')

            search = request.GET.get('search','')

            if search:
                queryset = filter_search_products(search, categories, queryset)

            totalProducts = queryset.count()

            if totalProducts == 0:
                return Response(
                    {'error':'No se han encontrado productos con esas características'}, 
                    status=404
                )

            totalPages = math.ceil(totalProducts/limit)

            if page > totalPages:
                return Response(
                    {
                        'error':'Número de página es superior al número máximo de páginas', 
                        'totalPages':totalPages
                    }, 
                    status=400
                )

            products = queryset[offset:(offset + limit)]

            productsSerializer = ProductInfoSerializer(products, many=True)

            return Response(
                {
                    'products':productsSerializer.data,
                    'totalPages':totalPages,
                    'page':int(page)
                },
                status=200
            )


        except Exception as err:
            print(err)
            return Response({'error':'Error interno en la ruta /admin_system/products'}, status=500)



class SetActiveProductApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]
    
    def post(self,request,product_id):
        try:
            if not str(product_id).isdigit():
                return Response({'error': 'ID inválido'}, status=400)

            product = Product.objects.get(id=product_id)

            product.active = not(product.active)
            product.save()

            return Response({'success':'Estado actualizado con éxito'},status=200)
        

        except Product.DoesNotExist as error:
            print(error)
            return Response({'error':'No se ha encontrado a ningún producto con ese id'}, status=404)

        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /admin_system/setActiveProduct'},status=500)
        


class ProductDataApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]

    def get(self,request,product_id):
        try:
            if not product_id.isdigit():
                return Response({'error': 'ID inválido'}, status=400)
            
            productData = Product.objects.get(id=int(product_id))

            productDataSerializer = ProductInfoSerializer(productData)

            categories = Category.objects.all()
            brands = Brand.objects.all()

            categoriesSerializer = CategorySerializer(categories,many=True)
            brandsSerializer = BrandSerializer(brands,many=True)

            return Response(
                {
                    'productData':productDataSerializer.data,
                    'categories':categoriesSerializer.data,
                    'brands':brandsSerializer.data
                }, 
                status=200
            )
        
        except Product.DoesNotExist as error:
            print(error)
            return Response({'error':'No se ha encontrado ningún producto con ese id'}, status=404)

        except Exception as err:
            print(err)
            return Response({'error':'Error interno en la ruta /admin_system/productData'}, status=500)



class EditProductDataApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsAdminRole]
    
    def post(self,request,product_id):
        try:
            if not product_id.isdigit():
                return Response({'error': 'ID inválido'}, status=400)
    
            serializer = EditProductDataSerializer(data=request.data)

            if not serializer.is_valid():
                first_key = list(serializer.errors.keys())[0]
                first_error = serializer.errors[first_key][0]

                return Response({'error':first_error},status=400)
            
            validated_data = serializer.validated_data
            
            product = Product.objects.get(id=int(product_id))
            
            new_data = {
                'name': validated_data.get('name'),
                'price': validated_data.get('price'),
                'stock': validated_data.get('stock'),
                'description': validated_data.get('description'),
                'brand_id': validated_data.get('brand_id'),
                'category_id': validated_data.get('category_id'),
                
            }

            changed = False

            for key, value in new_data.items():
                if getattr(product, key) != value:
                    changed = True
                    break

            if not changed:
                return Response({"error": "Al menos un campo debe ser distinto para actualizar"}, status=400)

            Product.objects.filter(id=product_id).update(**new_data)

            return Response({'success':'Datos cambiados con éxito'}, status=200)
        
        except Product.DoesNotExist as error:
            print(error)
            return Response({'error':'No se ha encontrado ningún producto con ese id'}, status=404)
            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /admin_system/editProductData'},status=500)
        