from django.urls import path
from .views import CreateOrderApiView

urlpatterns = [
    path('createOrder/', view=CreateOrderApiView.as_view(), name='Create Order'),
]