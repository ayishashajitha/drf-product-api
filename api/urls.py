from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)
from . import views

router = DefaultRouter()
router.register("products", views.ProductViewSet, basename="product")

urlpatterns = [
    path("demo/", views.demo, name="product-demo"),
    path("demo/login/", views.demo_login, name="product-demo-login"),
    path("algolia/search/", views.algolia_search, name="algolia-search"),
    path("hello/", views.first_api),
    path("token/", obtain_auth_token),
    path("jwt/create/", TokenObtainPairView.as_view(), name="jwt-create"),
    path("jwt/refresh/", TokenRefreshView.as_view(), name="jwt-refresh"),
    path("jwt/verify/", TokenVerifyView.as_view(), name="jwt-verify"),
    path("me/", views.me),
    path("", include(router.urls)),
]
