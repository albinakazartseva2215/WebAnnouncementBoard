import pytest

from ads.filters import AdFilter
from ads.models import Ad


@pytest.mark.django_db
def test_ad_filter_by_title(user):
    # Создаем несколько объявлений
    Ad.objects.create(title='iPhone 13', author=user)
    Ad.objects.create(title='Samsung Galaxy', author=user)
    Ad.objects.create(title='Xiaomi Phone', author=user)

    # Фильтруем по части названия
    queryset = Ad.objects.all()
    filterset = AdFilter({'title': 'Phone'}, queryset=queryset)

    result = filterset.qs
    assert result.count() == 2
    assert all('Phone' in ad.title for ad in result)


@pytest.mark.django_db
def test_ad_filter_empty_result(user):
    Ad.objects.create(title='iPhone 13', author=user)

    queryset = Ad.objects.all()
    filterset = AdFilter({'title': 'Nonexistent'}, queryset=queryset)

    result = filterset.qs
    assert result.count() == 0
