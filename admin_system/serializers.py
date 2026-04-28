from accounts.models import User
from rest_framework import serializers
from products.models import Product

class UserInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','first_name','last_name','username','email','date_joined']
