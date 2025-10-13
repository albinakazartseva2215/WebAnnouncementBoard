import pytest

from users.models import User


@pytest.mark.django_db
def test_user_creation(user):
    assert user.email == 'test@example.com'
    assert user.first_name == 'Test'
    assert user.last_name == 'User'
    assert user.password == 'test123'
    assert user.role == User.USER


@pytest.mark.django_db
def test_user_str(user):
    assert str(user) == 'test@example.com'


@pytest.mark.django_db
def test_user_admin_role(admin_user):
    assert admin_user.role == User.ADMIN
    assert admin_user.ADMIN
