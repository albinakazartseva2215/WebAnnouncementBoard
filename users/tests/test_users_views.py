import pytest
from django.core import mail
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import default_token_generator
from rest_framework import status

from users.models import User


@pytest.mark.django_db
def test_user_registration(api_client):
    data = {'email': 'newuser@example.com', 'password': 'newpass123'}

    response = api_client.post('/users/register/', data)
    assert response.status_code == status.HTTP_201_CREATED
    assert User.objects.filter(email='newuser@example.com').exists()

    user = User.objects.get(email='newuser@example.com')
    assert user.check_password('newpass123')
    assert user.is_active


@pytest.mark.django_db
def test_user_registration_invalid_data(api_client):
    data = {'email': 'invalid-email', 'password': 'short'}

    response = api_client.post('/users/register/', data)
    assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
def test_password_reset(api_client, user):
    data = {"email": user.email}

    response = api_client.post('/users/reset_password/', data)
    assert response.status_code == status.HTTP_200_OK
    assert len(mail.outbox) == 1
    assert 'Сброс пароля' in mail.outbox[0].subject
    assert user.email in mail.outbox[0].to


@pytest.mark.django_db
def test_password_reset_nonexistent_email(api_client):
    data = {'email': 'nonexistent@example.com'}

    response = api_client.post('/users/reset_password/', data)
    assert response.status_code == status.HTTP_200_OK
    assert 'Пользователь с таким email не существует' in response.data['message']


@pytest.mark.django_db
def test_password_reset_confirm(api_client, user):
    # Генерируем токен и uid
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)

    data = {'uid': uid, 'token': token, 'new_password': 'newpassword123'}

    response = api_client.post('/users/reset_password_confirm/', data)
    assert response.status_code == status.HTTP_200_OK

    user.refresh_from_db()
    assert user.check_password('newpassword123')


@pytest.mark.django_db
def test_password_reset_confirm_invalid_token(api_client, user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))

    data = {'uid': uid, 'token': 'invalid-token', 'new_password': 'newpassword123'}

    response = api_client.post('/users/reset_password_confirm/', data)
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'Неверная ссылка для сброса пароля' in response.data['error']
