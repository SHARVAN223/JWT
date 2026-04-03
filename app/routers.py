from app.views import StudentViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'users', StudentViewSet, basename='user')
urlpatterns = router.urls