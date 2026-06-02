from django.urls import path, include
from .import views
from rest_framework.routers import DefaultRouter
from .api_views import StudentViewSet

router = DefaultRouter()
router.register(r'students', StudentViewSet)

urlpatterns = [
    path('',views.myapp),
    path('edit/<int:id>/',views.edit_student, name='edit_student'),
    path('delete/<int:id>/',views.delete_student, name='delete_student'),
    path('search/', views.search_student, name='search_student'),
    path('api/', include(router.urls)),
]