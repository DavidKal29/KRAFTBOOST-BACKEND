from django.urls import path

from .views.users_views import UsersApiView, UserDataApiView, EditUserDataApiView, DeleteUserApiView, CreateNewUserApiView, ChangeRoleUserApiView
from .views.orders_views import OrdersApiView, ChangeStatusOrderApiView, FullOrderApiView, DeleteOrderApiView
from .views.products_views import ProductsApiView, SetActiveProductApiView, ProductDataApiView, EditProductDataApiView

urlpatterns = [
    path('users/',view=UsersApiView.as_view(),name='Users'),
    path('userData/<str:user_id>/',view=UserDataApiView.as_view(),name='User Data'),
    path('editUserData/<str:user_id>/',view=EditUserDataApiView.as_view(),name='Edit User Data'),
    path('deleteUser/<str:user_id>/',view=DeleteUserApiView.as_view(),name='Delete User'),
    path('orders/',view=OrdersApiView.as_view(),name='All Orders'),
    path('changeStatusOrder/<str:order_id>/',view=ChangeStatusOrderApiView.as_view(),name='Change Status Order'),
    path('fullOrder/<str:number>/',view=FullOrderApiView.as_view(),name='Full Order'),
    path('deleteOrder/<int:order_id>/',view=DeleteOrderApiView.as_view(),name='Delete Order'),
    path('products/',view=ProductsApiView.as_view(),name='Products'),
    path('setActiveProduct/<str:product_id>/',view=SetActiveProductApiView.as_view(),name='Set Active Product'),
    path('productData/<str:product_id>/',view=ProductDataApiView.as_view(),name='Product Data'),
    path('editProductData/<str:product_id>/',view=EditProductDataApiView.as_view(),name='Edit Product Data'),
    path('createNewUser/',view=CreateNewUserApiView.as_view(),name='Create New User'),
    path('changeRoleUser/<str:user_id>/',view=ChangeRoleUserApiView.as_view(),name='Change Role User')
]