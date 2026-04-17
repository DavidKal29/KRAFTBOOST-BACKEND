from django.urls import path
from .views import AddFavoriteApiView, DeleteFavoriteApiView, CheckFavoriteApiView

urlpatterns = [
    path('addFavorite/', view=AddFavoriteApiView.as_view(), name='Add Favorite'),
    path('deleteFavorite/', view=DeleteFavoriteApiView.as_view(), name='Delete Favorite'),
    path('checkFavorite/<int:product_id>', view=CheckFavoriteApiView.as_view(), name='Check Favorite'),
]