from django.urls import path
from .views import index,tur,mag,bron,baylanis

urlpatterns=[
    path('index',index),
    path('tur',tur),
    path('mag',mag),
    path('bron',bron),
    path('baylanis',baylanis)
]