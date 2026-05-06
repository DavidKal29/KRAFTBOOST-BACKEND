from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.auth_middleware import AuthMiddleware
from products.models import Product
from .models import Favorite
from .serializers import FavoriteSerializer
from rest_framework.permissions import IsAuthenticated
from accounts.permissions.is_client_role import IsClientRole


class AddFavoriteApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsClientRole]
    def post(self,request):
        try:
            user = request.user

            product_id = request.data.get('product_id')

            if not product_id:
                return Response({'error':'El id del producto es obligatorio'}, status=400)

            try:
                product = Product.objects.get(id=product_id)
            except Product.DoesNotExist:
                return Response({'error':'El producto que intentas añadir a favoritos no existe'}, status=400)
            

            favorite, created = Favorite.objects.get_or_create(
                user=user,
                product=product
            )

            if not created:
                return Response({'error': 'Ya está en favoritos'}, status=400)
            

            return Response({'success':f'{product.name} añadido a favoritos'},status=201)

            
        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/addFavorite'},status=500)


class DeleteFavoriteApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsClientRole]
    def delete(self,request,product_id):
        try:
            user = request.user

            try:
                favorite = Favorite.objects.get(product_id=product_id,user_id=user.id)
                
                favorite.delete()
                
                return Response({'success':'Producto eliminado de favoritos'}, status=200)

            except Favorite.DoesNotExist:
                return Response({'error':'El producto que intentas quitar no está añadido a la lista de favoritos'}, status=404)
            

        except Exception as error:
            print(error)

            return Response({'error':'Error interno en /accounts/deleteFavorite'},status=500)
        

class CheckFavoriteApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsClientRole]

    def get(self, request, product_id):
        try:
            user = request.user

            is_favorite = Favorite.objects.filter(
                user_id=user.id,
                product_id=product_id
            ).exists()

            return Response({'is_favorite': is_favorite}, status=200)

        except Exception as error:
            print(error)
            return Response(
                {'error': 'Error interno en /accounts/checkFavorite'},
                status=500
            )
        
class FavoriteProductsApiView(APIView):
    authentication_classes = [AuthMiddleware]
    permission_classes =[IsAuthenticated,IsClientRole]

    def get(self,request):
        try:
            user = request.user

            userFavorites = Favorite.objects.filter(user_id=user.id)

            userFavoritesSerializer = FavoriteSerializer(userFavorites, many=True)

            return Response({'favorites':userFavoritesSerializer.data}, status=200)
        
        except Exception as err:
            print(err)
            return Response({'error':'Error interno en la ruta /favorites/userFavorites'}, status=500)