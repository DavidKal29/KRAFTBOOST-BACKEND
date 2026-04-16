from django.urls import path
from .views import AddFavoriteApiView

urls = [
    path('addFavorite/', view=AddFavoriteApiView.as_view(), name='Add Favorite')
]