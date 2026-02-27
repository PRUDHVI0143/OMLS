from rest_framework import viewsets, permissions, filters
from django.core.cache import cache
from .models import Category, Course, Module, Lecture
from .serializers import CategorySerializer, CourseSerializer, CourseDetailSerializer, ModuleSerializer, LectureSerializer
from django_filters.rest_framework import DjangoFilterBackend

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = (permissions.AllowAny,)

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.filter(is_published=True)
    serializer_class = CourseSerializer
    filter_backends = (DjangoFilterBackend, filters.OrderingFilter, filters.SearchFilter)
    filterset_fields = ('category', 'level')
    ordering_fields = ('price', 'created_at')
    search_fields = ('title', 'description')

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CourseDetailSerializer
        return CourseSerializer

    def list(self, request, *args, **kwargs):
        # Redis Caching for Course List
        cache_key = f"course_list_{request.query_params.urlencode()}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return Response(cached_data)
        
        response = super().list(request, *args, **kwargs)
        cache.set(cache_key, response.data, timeout=60*15) # 15 min TTL
        return response

class InstructorCourseViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer
    permission_classes = (permissions.IsAuthenticated,) # Should be IsInstructor

    def get_queryset(self):
        return Course.objects.filter(instructor=self.request.user)

    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)
