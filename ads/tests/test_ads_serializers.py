import pytest

from ads.serializers import AdSerializer, ReviewSerializer


@pytest.mark.django_db
def test_ad_serializer(ad):
    serializer = AdSerializer(instance=ad)
    data = serializer.data

    assert data['title'] == ad.title
    assert data['price'] == ad.price
    assert data['description'] == ad.description
    assert data['author'] == ad.author.id


@pytest.mark.django_db
def test_ad_serializer_create(user):
    data = {'title': 'New Ad', 'price': 1500, 'description': 'New description'}

    serializer = AdSerializer(data=data)
    assert serializer.is_valid()

    ad = serializer.save(author=user)
    assert ad.title == 'New Ad'
    assert ad.author == user


@pytest.mark.django_db
def test_review_serializer(review):
    serializer = ReviewSerializer(instance=review)
    data = serializer.data

    assert data['text'] == review.text
    assert data['author'] == review.author.id
    assert data['ad'] == review.ad.id


@pytest.mark.django_db
def test_review_serializer_create(user, ad):
    data = {'text': 'Excellent product!', 'ad': ad.id}

    serializer = ReviewSerializer(data=data)
    assert serializer.is_valid()

    review = serializer.save(author=user)
    assert review.text == 'Excellent product!'
    assert review.author == user
    assert review.ad == ad
