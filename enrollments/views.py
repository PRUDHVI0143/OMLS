from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Enrollment, LectureProgress
from .serializers import EnrollmentSerializer, LectureProgressSerializer
from courses.models import Course, Lecture

class EnrollmentViewSet(viewsets.ModelViewSet):
    serializer_class = EnrollmentSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Enrollment.objects.filter(student=self.request.user)

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)

class ProgressViewSet(viewsets.ModelViewSet):
    serializer_class = LectureProgressSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return LectureProgress.objects.filter(enrollment__student=self.request.user)

    def update_progress(self, request, lecture_id):
        # Custom logic to mark lecture as completed
        pass
