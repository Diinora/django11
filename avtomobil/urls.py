from django.urls import path
from .views import index,avtomobil,mag,baha,baylanis

urlpatterns=[
    path('index',index),
    path('avtomobil',avtomobil),
    path('magliwmat',mag),
    path('baha',baha),
    path('baylanis',baylanis)
]