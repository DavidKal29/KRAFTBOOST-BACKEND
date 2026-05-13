from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import CategorySerializer, ProductCardSerializer, BrandSerializer, ProductInfoSerializer
from .models import Category, Product, Brand
from .constants import prices, categories
from .utils import filter_search_products

class HomeProductsApiView(APIView):
    def get(self,request):
        try:
            newProducts = Product.objects.all().filter(stock__gt=0, active=True).order_by('-created_at', '-id')[:8]
            categories = Category.objects.all()
            popularProducts = Product.objects.all().filter(stock__gt=0, active=True).order_by('-sales', '-id')[:8]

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

            queryset = Product.objects.filter(**filters,active=True,stock__gt=0).order_by('-' + order, '-id')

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


class ProductFiltersApiView(APIView):
    def get(self,request):
        try:
            brands = Brand.objects.all()
            categories = Category.objects.all()

            brandsSerializer = BrandSerializer(brands, many=True)
            categoriesSerializer = CategorySerializer(categories, many=True)

            return Response(
                {
                    'brands': brandsSerializer.data,
                    'categories': categoriesSerializer.data,
                    'prices': prices
                }
                ,status=200
            )
        
        except Exception as err:
                print(err)
                return Response({'error':'Error interno en la ruta /products/productFilters'}, status=500)
        


class ProductInfoApiView(APIView):
    def get(self,request,product_name):
        try:
            if not hasattr(request.user, 'role') or request.user.role not in ['admin','superadmin']:
                product = Product.objects.filter(name=product_name,active=True).first()
            else:
                product = Product.objects.filter(name=product_name).first()

            if not product:
                return Response({'error':'No se han encontrado ningún producto con ese nombre'}, status=404)
            
            
            productSerializer = ProductInfoSerializer(product)
            
            return Response({'product':productSerializer.data},status=200)
        
        except Exception as err:
                print(err)
                return Response({'error':'Error interno en la ruta /products/productInfo'}, status=500)
