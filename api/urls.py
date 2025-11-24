from django.urls import path

from api.views import  ProductDetail, ProductListCreate

urlpatterns = [
    path("", ProductListCreate.as_view()),
    path("<uuid:pk>/", ProductDetail.as_view())
]
