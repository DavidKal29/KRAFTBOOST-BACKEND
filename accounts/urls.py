from django.urls import path
from .views import RegisterApiView, LoginApiView, ForgotPasswordApiView, ChangePasswordApiView

urlpatterns = [
    path('register/', view=RegisterApiView.as_view(), name='Register'),
    path('login/', view=LoginApiView.as_view(), name='Login'),
    path('forgotPassword/', view=ForgotPasswordApiView.as_view(), name='Forgot Password'),
    path('changePassword/<str:token>/', view=ChangePasswordApiView.as_view(), name='Change Password'),
]