from rest_framework import views, permissions
from rest_framework.response import Response
from django.core.cache import cache
from django.db.models import Count, Sum
from accounts.models import User
from courses.models import Course
from enrollments.models import Enrollment

class AdminAnalyticsView(views.APIView):
    permission_classes = (permissions.IsAdminUser,)

    def get(self, request):
        cache_key = 'admin_analytics'
        cached_data = cache.get(cache_key)
        if cached_data:
            return Response(cached_data)

        data = {
            'total_users': User.objects.count(),
            'total_courses': Course.objects.count(),
            'total_enrollments': Enrollment.objects.count(),
            'total_revenue': Course.objects.filter(enrollments__isnull=False).aggregate(Sum('price'))['price__sum'] or 0
        }
        cache.set(cache_key, data, timeout=60*15)
        return Response(data)

class TopCoursesView(views.APIView):
    permission_classes = (permissions.IsAdminUser,)

    def get(self, request):
        cache_key = 'top_courses'
        cached_data = cache.get(cache_key)
        if cached_data:
            return Response(cached_data)

        courses = Course.objects.annotate(enrollment_count=Count('enrollments')).order_choices('-enrollment_count')[:5]
        data = [{'title': c.title, 'enrollments': c.enrollment_count} for c in courses]
        cache.set(cache_key, data, timeout=60*15)
        return Response(data)
