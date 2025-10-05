from rest_framework.routers import DefaultRouter
from .views import ListingsViewSet, BookingViewSet

router = DefaultRouter()
router.register(r'listings', ListingsViewSet, basename='listings')
router.register(r'bookings', BookingViewSet, basename='bookings')

urlpatterns = router.urls