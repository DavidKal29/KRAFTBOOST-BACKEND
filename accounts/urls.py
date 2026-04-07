from django.urls import path
from .views import RegisterApiView, LoginApiView, ForgotPasswordApiView

urlpatterns = [
    path('register/', view=RegisterApiView.as_view(), name='Register'),
    path('login/', view=LoginApiView.as_view(), name='Login'),
    path('forgotPassword/', view=ForgotPasswordApiView.as_view(), name='Forgot Password'),
]