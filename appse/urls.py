from django.urls import path
from . import views  # <-- esta línea es la clave

urlpatterns = [
    path('', views.index, name="index"),
    path('acerca_de/', views.acercade, name="acercade"),
]
