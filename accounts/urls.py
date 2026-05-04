from django.urls import path
from .views.auth_views import RegisterApiView, LoginApiView, ForgotPasswordApiView, ChangePasswordApiView
from .views.dashboard_views import DashboardApiView, EditUserDataApiView, DeleteUserApiView, EditUserAddressApiView, DeleteAddressApiView, LogoutApiView

urlpatterns = [
    path('register/', view=RegisterApiView.as_view(), name='Register'),
    path('login/', view=LoginApiView.as_view(), name='Login'),
    path('forgotPassword/', view=ForgotPasswordApiView.as_view(), name='Forgot Password'),
    path('changePassword/<str:token>/', view=ChangePasswordApiView.as_view(), name='Change Password'),
    path('dashboard/', view=DashboardApiView.as_view(), name='Dashboard'),
    path('editUserData/', view=EditUserDataApiView.as_view(), name='Edit User Data'),
    path('deleteUser/', view=DeleteUserApiView.as_view(), name='Delete User'),
    path('editUserAddress/', view=EditUserAddressApiView.as_view(), name='Edit User Address'),
    path('deleteAddress/', view=DeleteAddressApiView.as_view(), name='Delete Address'),
    path('logout/', view=LogoutApiView.as_view(), name='Logout'),
]