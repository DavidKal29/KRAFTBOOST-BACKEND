from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.auth_middleware import AuthMiddleware
from products.models import Product
from .models import Favorite


class AddFavoriteApiView(APIView):
    authentication_classes = [AuthMiddleware]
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