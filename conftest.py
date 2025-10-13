import pytest

from ads.models import Ad, Review
from users.models import User


@pytest.fixture(autouse=True)
def media_root(settings, tmpdir):
    settings.MEDIA_ROOT = tmpdir.mkdir("media")


@pytest.fixture
def user():
    return User.objects.create(email="test@example.com", password="test123", first_name="Test", last_name="User")


@pytest.fixture
def admin_user():
    user = User.objects.create(email="admin@example.com", password="admin123", first_name="Admin", last_name="User")
    user.role = User.ADMIN
    user.save()
    return user


@pytest.fixture
def ad(user):
    return Ad.objects.create(title="Test Ad", price=1000, description="Test description", author=user)


@pytest.fixture
def review(user, ad):
    return Review.objects.create(text="Good product!", author=user, ad=ad)


@pytest.fixture
def api_client():
    from rest_framework.test import APIClient

    return APIClient()


@pytest.fixture
def authenticated_api_client(api_client, user):
    api_client.force_authenticate(user=user)
    return api_client
