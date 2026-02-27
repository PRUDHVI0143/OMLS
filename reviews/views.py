from rest_framework import viewsets, permissions
from .models import Review
from .serializers import ReviewSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)

    def get_queryset(self):
        course_id = self.request.query_params.get('course_id')
        if course_id:
            return Review.objects.filter(course_id=course_id)
        return Review.objects.all()

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)

class MyReviewViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Review.objects.filter(student=self.request.user)
