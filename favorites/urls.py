from django.urls import path
from .views import AddFavoriteApiView, DeleteFavoriteApiView, CheckFavoriteApiView, FavoriteProductsApiView

urlpatterns = [
    path('addFavorite/', view=AddFavoriteApiView.as_view(), name='Add Favorite'),
    path('deleteFavorite/<int:product_id>/', view=DeleteFavoriteApiView.as_view(), name='Delete Favorite'),
    path('checkFavorite/<int:product_id>/', view=CheckFavoriteApiView.as_view(), name='Check Favorite'),
    path('favoriteProducts/', view=FavoriteProductsApiView.as_view(), name='User Favorites'),
]