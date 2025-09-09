from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from ads.filters import AdFilter
from ads.models import Ad, Review
from ads.paginators import CustomPagination
from ads.serializers import AdSerializer, ReviewSerializer
from users.permissions import IsAdmin, IsUser


class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.all()
    serializer_class = AdSerializer
    pagination_class = CustomPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = AdFilter

    def perform_create(self, serializer):
        """Метод perform_create из Django REST Framework (DRF),
        предназначенный для кастомизации процесса создания объектов через API."""
        ad = serializer.save()  # создаёт объект Course из валидных данных
        ad.author = self.request.user  # Привязывает текущего пользователя к полю author
        ad.save()  # Сохраняет объект с обновлёнными данными

    def get_permissions(self):
        if self.action == "create":
            self.permission_classes = [IsAuthenticated]
        elif self.action in ["destroy", "update", "partial_update", "retrieve"]:
            self.permission_classes = [IsAuthenticated, IsAdmin | IsUser]
        else:
            self.permission_classes = [AllowAny]
        return [permission() for permission in self.permission_classes]


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    pagination_class = CustomPagination

    def perform_create(self, serializer):
        """Метод perform_create из Django REST Framework (DRF),
        предназначенный для кастомизации процесса создания объектов через API."""
        review = serializer.save()  # создаёт объект Review из валидных данных
        review.author = self.request.user  # Привязывает текущего пользователя к полю author
        review.save()  # Сохраняет объект с обновлёнными данными

    def get_permissions(self):
        if self.action == ["create", "list"]:
            self.permission_classes = [IsAuthenticated]
        else:
            self.permission_classes = [IsAuthenticated, IsAdmin | IsUser]
        return [permission() for permission in self.permission_classes]
