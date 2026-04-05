from django.urls import path
from .views import RegisterApiView, LoginApiView

urlpatterns = [
    path('register/', view=RegisterApiView.as_view(), name='Register'),
    path('login/', view=LoginApiView.as_view(), name='Login'),
]