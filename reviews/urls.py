from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ReviewViewSet, MyReviewViewSet

router = DefaultRouter()
router.register(r'reviews', ReviewViewSet, basename='reviews')
router.register(r'reviews/my', MyReviewViewSet, basename='my-reviews')

urlpatterns = [
    path('', include(router.urls)),
    path('courses/<int:course_id>/reviews/', ReviewViewSet.as_view({'get': 'list', 'post': 'create'}), name='course-reviews'),
]
