from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet, CategoryViewSet, InstructorCourseViewSet

router = DefaultRouter()
router.register(r'courses', CourseViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'instructor/courses', InstructorCourseViewSet, basename='instructor-courses')

urlpatterns = [
    path('', include(router.urls)),
]
