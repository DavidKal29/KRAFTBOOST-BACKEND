from django.urls import path
from .views import HomeProductsApiView

urlpatterns = [
    path('homeProducts/', view=HomeProductsApiView.as_view(), name='HomeProducts')
]