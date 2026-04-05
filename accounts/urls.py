from django.urls import path
from .views import RegisterApiView

urlpatterns = [
    path('register/', view=RegisterApiView.as_view(), name='Register'),
]