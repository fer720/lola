from django.urls import path
from . import views 

urlpatterns = [
    path('saludo/', views.lero, name="lero"),
    path('saludo1/', views.hola, name="hola"),
]