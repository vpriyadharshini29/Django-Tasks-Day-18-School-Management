from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('schools/<int:pk>/', views.school_detail, name='school_detail'),
    # API endpoints (names for browsable API)
    path('api/schools/', views.SchoolListCreateAPI.as_view(), name='api_schools'),
    path('api/schools/<int:pk>/', views.SchoolDetailAPI.as_view(), name='api_school_detail'),
    path('api/teachers/', views.TeacherListAPI.as_view(), name='api_teachers'),
]
