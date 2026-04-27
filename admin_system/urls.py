from django.urls import path
from .views import UsersApiView

urlpatterns = [
    path('users/',view=UsersApiView.as_view(),name='Users')
]