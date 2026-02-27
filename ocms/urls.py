from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Web Links (Frontend)
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('login/', TemplateView.as_view(template_name='login.html'), name='login'),
    path('register/', TemplateView.as_view(template_name='register.html'), name='register'),
    path('portal/', TemplateView.as_view(template_name='portal.html'), name='portal'),
    path('portal/my-courses/', TemplateView.as_view(template_name='portal.html'), name='my_courses'),
    path('portal/live-classes/', TemplateView.as_view(template_name='portal.html'), name='live_classes'),
    path('portal/mock-tests/', TemplateView.as_view(template_name='portal.html'), name='mock_tests'),
    path('portal/performance/', TemplateView.as_view(template_name='portal.html'), name='performance'),
    path('portal/settings/', TemplateView.as_view(template_name='portal.html'), name='settings'),
    path('course-detail/', TemplateView.as_view(template_name='course-detail.html'), name='course_detail'),
    path('lesson/', TemplateView.as_view(template_name='lesson.html'), name='lesson'),
    
    # API Links
    path('admin/', admin.site.urls),
    path('api/', include('accounts.urls')),
    path('api/', include('courses.urls')),
    path('api/', include('enrollments.urls')),
    path('api/', include('reviews.urls')),
    path('api/', include('dashboard.urls')),
] + static('/', document_root=settings.BASE_DIR / 'frontend')
