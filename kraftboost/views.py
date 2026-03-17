from rest_framework.views import APIView
from rest_framework.response import Response


class IndexApiView(APIView):
    
    def get(self,request):
        return Response("Bienvenido a la API de KraftBoost")
