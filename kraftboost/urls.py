from django.contrib import admin
from django.urls import path, include
from .views import IndexApiView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexApiView.as_view(), name="Index"),
    path('products/', include('products.urls')),
    path('accounts/',include('accounts.urls')),
    path('favorites/',include('favorites.urls')),
    path('orders/',include('orders.urls')),
    path('admin_system/',include('admin_system.urls'))
]
