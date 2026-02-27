from django.urls import path
from .views import EnrollmentViewSet

enroll_list = EnrollmentViewSet.as_view({'post': 'create'})
my_courses = EnrollmentViewSet.as_view({'get': 'list'})

urlpatterns = [
    path('enroll/', enroll_list, name='enroll-course'),
    path('my-courses/', my_courses, name='my-courses'),
    path('course/<int:course_id>/progress/', EnrollmentViewSet.as_view({'get': 'retrieve'}), name='course-progress'),
]
