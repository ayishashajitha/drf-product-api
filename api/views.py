from django.http import JsonResponse
from django.shortcuts import render
from django.db.models import Q
from django.conf import settings
from django.views.decorators.http import require_GET
import requests
from rest_framework import filters, mixins, permissions, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Product
from .permissions import ProductPermissionMixin
from .pagination import ProductPagination
from .serializers import ProductSerializer


def first_api(request):
    data = {"message": "Hello from my first API", "framework": "Django"}
    return JsonResponse(data)


def demo(request):
    return render(request, "api/demo.html")


def demo_login(request):
    return render(request, "api/login.html")


@require_GET
def algolia_search(request):
    if not settings.ALGOLIA_APP_ID or not settings.ALGOLIA_SEARCH_KEY:
        return JsonResponse({"error": "Algolia search credentials are not configured."}, status=503)
    query = request.GET.get("q", "")
    endpoint = (
        f"https://{settings.ALGOLIA_APP_ID}-dsn.algolia.net/1/indexes/"
        f"{settings.ALGOLIA_INDEX_NAME}/query"
    )
    try:
        response = requests.post(
            endpoint,
            headers={
                "X-Algolia-Application-Id": settings.ALGOLIA_APP_ID,
                "X-Algolia-API-Key": settings.ALGOLIA_SEARCH_KEY,
                "Content-Type": "application/json",
            },
            json={"query": query, "hitsPerPage": 20},
            timeout=8,
        )
        response.raise_for_status()
        return JsonResponse(response.json())
    except requests.RequestException:
        return JsonResponse({"error": "Algolia search is temporarily unavailable."}, status=502)


class ProductViewSet(
    ProductPermissionMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = ProductSerializer
    pagination_class = ProductPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ["name", "desc"]

    def get_queryset(self):
        products = Product.objects.all()
        if self.request.user.is_authenticated:
            products = products.filter(
                Q(owner=self.request.user) | Q(is_public=True)
            )
        else:
            products = products.filter(is_public=True)

        tag_name = self.request.query_params.get("tag")
        if tag_name:
            products = products.filter(tags__name__iexact=tag_name)
        return products.distinct()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def me(request):
    return Response({
        "username": request.user.username,
        "is_staff": request.user.is_staff,
    })
