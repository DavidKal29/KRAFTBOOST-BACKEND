from django.urls import path
from .views import CreateOrderApiView, UserOrdersApiView, UserFullOrderApiView, DeleteUserOrderApiView

urlpatterns = [
    path('createOrder/', view=CreateOrderApiView.as_view(), name='Create Order'),
    path('userOrders/', view=UserOrdersApiView.as_view(), name='User Orders'),
    path('userFullOrder/<str:number>/', view=UserFullOrderApiView.as_view(), name='User Full Order'),
    path('deleteUserOrder/<int:order_id>/', view=DeleteUserOrderApiView.as_view(), name='Delete User Order'),
]