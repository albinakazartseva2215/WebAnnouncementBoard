from rest_framework.routers import SimpleRouter

from ads.apps import AdsConfig
from ads.views import AdViewSet, ReviewViewSet

app_name = AdsConfig.name

router = SimpleRouter()
router.register('ads', AdViewSet, basename='ads')
router.register('reviews', ReviewViewSet, basename='reviews')

urlpatterns = router.urls
