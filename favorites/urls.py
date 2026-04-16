from django.urls import path
from .views import AddFavoriteApiView, DeleteFavoriteApiView

urls = [
    path('addFavorite/', view=AddFavoriteApiView.as_view(), name='Add Favorite'),
    path('deleteFavorite/', view=DeleteFavoriteApiView.as_view(), name='Delete Favorite')
]