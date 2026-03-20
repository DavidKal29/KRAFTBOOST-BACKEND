from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import CategorySerializer, ProductCardSerializer
from .models import Category, Product

class HomeProductsApiView(APIView):
    def get(self,request):
        try:
            newProducts = Product.objects.all().order_by('-created_at', '-id')[:8]
            categories = Category.objects.all()
            popularProducts = Product.objects.all().order_by('-sales', '-id')[:8]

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


class ShopProductsApiView(APIView):
    def get(self,request):
        try:
            import math 
            
            try:
                page = int(request.GET.get('page',"1"))

                if page < 1:
                    return Response({'error':'El número de página debe ser mínimo 1'}, status=400)

            except:
                return Response({'error':'El número de página debe ser un entero'}, status=400)

            limit = 12
            offset = 12 * (int(page) - 1)

            allProducts = Product.objects.all().order_by('-created_at', '-id')
            totalProducts = allProducts.count()

            totalPages = math.ceil(totalProducts/limit)

            if page > totalPages:
                return Response(
                    {
                        'error':'Número de página es superior al número máximo de páginas', 
                        'totalPages':totalPages
                    }, 
                    status=400
                )

            products = allProducts[offset:(offset + limit)]

            productsSerializer = ProductCardSerializer(products, many=True)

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
            return Response({'error':'Error interno en la ruta /products/shopProducts'}, status=500)
