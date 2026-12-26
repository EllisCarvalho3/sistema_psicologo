from django.urls import path

from .views import InicioView

app_name = "painel"

urlpatterns = [
    path("", InicioView.as_view(), name="inicio"),
]
