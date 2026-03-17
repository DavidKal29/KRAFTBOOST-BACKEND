from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import CategorySerializer, ProductCardSerializer
from .models import Category, Product

class HomeProductsApiView(APIView):
    def get(self,request):
        try:
            newProducts = Product.objects.all().order_by('-created_at')[:8]
            categories = Category.objects.all()
            popularProducts = Product.objects.all().order_by('-sales')[:8]

            newProductsSerializer = ProductCardSerializer(newProducts, many=True)
            categoriesSerializer = CategorySerializer(categories, many=True)
            popularProductsSerializer = ProductCardSerializer(popularProducts, many=True)

            return Response(
                {
                    'newProducts':newProductsSerializer.data,
                    'categories':categoriesSerializer.data,
                    'popularProducts':popularProductsSerializer.data
                },
                status=200
            )
        except Exception as err:
            print(err)
            return Response({'error':'Error interno en la ruta /products/homeProducts'}, status=500)
