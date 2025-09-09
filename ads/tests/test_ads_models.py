import pytest

from ads.models import Ad, Review
from users.models import User


@pytest.mark.django_db
def test_ad_creation(ad):
    assert ad.title == 'Test Ad'
    assert ad.price == 1000
    assert ad.description == 'Test description'
    assert ad.author.email == 'test@example.com'
    assert ad.created_at is not None


@pytest.mark.django_db
def test_ad_str(ad):
    assert str(ad) == 'Test Ad'


@pytest.mark.django_db
def test_ad_ordering():
    # Создаем несколько объявлений с разными датами
    user = User.objects.create(email='test2@example.com', password='test123')
    ad1 = Ad.objects.create(title='Ad 1', author=user)
    ad2 = Ad.objects.create(title='Ad 2', author=user)

    # Проверяем, что объявления отсортированы по убыванию даты создания
    ads = Ad.objects.all()
    assert ads[0] == ad2  # Самый новый
    assert ads[1] == ad1  # Самый старый


@pytest.mark.django_db
def test_review_creation(review, ad, user):
    assert review.text == 'Good product!'
    assert review.author == user
    assert review.ad == ad
    assert review.created_at is not None


@pytest.mark.django_db
def test_review_str_with_ad(review, ad):
    assert ad.title in str(review)


@pytest.mark.django_db
def test_review_str_without_ad(user):
    review = Review.objects.create(text='Test review', author=user)
    assert 'Отзыв от' in str(review)
