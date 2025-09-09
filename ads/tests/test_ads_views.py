import pytest
from rest_framework import status

from ads.models import Ad, Review
from users.models import User


@pytest.mark.django_db
def test_ad_list(api_client, ad):
    response = api_client.get('/ads/ads/')
    assert response.status_code == status.HTTP_200_OK
    assert response.data['count'] == 1
    assert response.data['results'][0]['title'] == ad.title


@pytest.mark.django_db
def test_ad_create(authenticated_api_client, user):
    data = {'title': 'New Ad', 'price': 2000, 'description': 'New ad description'}

    response = authenticated_api_client.post('/ads/ads/', data)
    assert response.status_code == status.HTTP_201_CREATED
    assert Ad.objects.count() == 1
    assert Ad.objects.first().author == user


@pytest.mark.django_db
def test_ad_create_unauthenticated(api_client):
    data = {'title': 'New Ad', 'price': 2000, 'description': 'New ad description'}

    response = api_client.post('/ads/ads/', data)
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
def test_ad_update_owner(authenticated_api_client, ad, user):
    data = {'title': 'Updated Title'}
    response = authenticated_api_client.patch(f'/ads/ads/{ad.id}/', data)
    assert response.status_code == status.HTTP_200_OK
    ad.refresh_from_db()
    assert ad.title == 'Updated Title'


@pytest.mark.django_db
def test_ad_filter_by_title(api_client, ad):
    # Создаем еще одно объявление с другим названием
    user = User.objects.get(email='test@example.com')
    Ad.objects.create(title='Different Ad', author=user)

    response = api_client.get('/ads/ads/?title=Test')
    assert response.status_code == status.HTTP_200_OK
    assert response.data['count'] == 1
    assert response.data['results'][0]['title'] == 'Test Ad'


@pytest.mark.django_db
def test_review_list(authenticated_api_client, review):
    response = authenticated_api_client.get('/ads/reviews/')
    assert response.status_code == status.HTTP_200_OK
    assert response.data['count'] == 1
    assert response.data['results'][0]['text'] == review.text


@pytest.mark.django_db
def test_review_create(authenticated_api_client, user, ad):
    data = {'text': 'New review text', 'ad': ad.id}

    response = authenticated_api_client.post('/ads/reviews/', data)
    assert response.status_code == status.HTTP_201_CREATED
    assert Review.objects.count() == 1
    assert Review.objects.first().author == user
