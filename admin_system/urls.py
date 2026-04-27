from django.urls import path
from .views import UsersApiView, UserDataApiView, EditUserDataApiView, DeleteUserApiView, OrdersApiView, ChangeStatusOrderApiView

urlpatterns = [
    path('users/',view=UsersApiView.as_view(),name='Users'),
    path('userData/<str:user_id>',view=UserDataApiView.as_view(),name='User Data'),
    path('editUserData/<str:user_id>',view=EditUserDataApiView.as_view(),name='Edit User Data'),
    path('deleteUser/<str:user_id>',view=DeleteUserApiView.as_view(),name='Delete User'),
    path('orders/',view=OrdersApiView.as_view(),name='All Orders'),
    path('changeStatusOrder/<str:order_id>',view=ChangeStatusOrderApiView.as_view(),name='Change Status Order')
]