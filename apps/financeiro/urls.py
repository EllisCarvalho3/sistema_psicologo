from django.urls import path

from .views import LancamentosView

app_name = "financeiro"

urlpatterns = [
    path("", LancamentosView.as_view(), name="lancamentos"),
]
