import pytest
from rest_framework.test import APIRequestFactory

from users.models import User
from users.permissions import IsAdmin, IsUser
from ads.models import Ad


@pytest.mark.django_db
def test_is_admin_permission(admin_user):
    factory = APIRequestFactory()
    request = factory.get("/")
    request.user = admin_user

    from django.contrib.auth.models import Group

    admin_group, created = Group.objects.get_or_create(name='Admin')
    admin_user.groups.add(admin_group)

    permission = IsAdmin()
    assert permission.has_permission(request, None) is True


@pytest.mark.django_db
def test_is_user_permission(user):
    factory = APIRequestFactory()
    request = factory.get("/")
    request.user = user

    # Создаем объект, принадлежащий пользователю
    ad = Ad.objects.create(title='Test Ad', author=user)

    permission = IsUser()
    assert permission.has_object_permission(request, None, ad) is True

    # Создаем другого пользователя и объект
    other_user = User.objects.create(email='other@example.com', password='test123')
    other_ad = Ad.objects.create(title='Other Ad', author=other_user)

    # Проверяем, что пользователь не имеет доступа к чужому объекту
    assert permission.has_object_permission(request, None, other_ad) is False
