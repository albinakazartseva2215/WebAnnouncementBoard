import pytest

from users.serializers import UserSerializer


@pytest.mark.django_db
def test_user_serializer(user):
    serializer = UserSerializer(instance=user)
    data = serializer.data

    assert data['email'] == user.email
    assert 'password' not in data


@pytest.mark.django_db
def test_user_serializer_create():
    data = {'email': 'newuser@example.com', 'password': 'newpass123'}

    serializer = UserSerializer(data=data)
    assert serializer.is_valid()

    user = serializer.save()
    assert user.email == 'newuser@example.com'
    assert user.check_password('newpass123')


@pytest.mark.django_db
def test_user_serializer_invalid_data():
    data = {'email': 'invalid-email', 'password': 'short'}

    serializer = UserSerializer(data=data)
    assert not serializer.is_valid()
    assert 'email' in serializer.errors
