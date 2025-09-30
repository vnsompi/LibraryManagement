from django.urls import path
from .views import  LoginView, Student_List, Student_Detail, Teacher_Detail, Teacher_List, SchoolAdmin_Detail, SchoolAdmin_List, BookViewSet, UserRegistrationView
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

schema_view = get_schema_view(
   openapi.Info(
      title="LIBRARY MANAGEMENT API",
      default_version='v1',
      description="Documentation de l'API pour le projet Library",
      terms_of_service="https://www.example.com/terms/",
      contact=openapi.Contact(email="contact@example.com"),
      license=openapi.License(name="MIT License"),
   ),
   public=True,
   permission_classes=[permissions.AllowAny],
)


urlpatterns = [

    # pour le user 
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
   
    # for BookViewSet
    path('books', BookViewSet.as_view({'get': 'list', 'post': 'create'}), name='book-list'),
    path('books/<int:pk>/', BookViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='book-detail'),
    # pour le Student
    path('student_list',Student_List.as_view(), name='student-list'),
    path('student_detail/<int:pk>/',Student_Detail.as_view(), name='student-detail'),
    # pour le Teacher
    path('teacher_list',Teacher_List.as_view(), name='teacher-list'),
    path('teacher_detail/<int:pk>/',Teacher_Detail.as_view(), name='teacher-detail'),
    # pour le SchoolAdmin
    path('schooladmin_list',SchoolAdmin_List.as_view(), name='schooladmin-list'),
    path('schooladmin_detail/<int:pk>/',SchoolAdmin_Detail.as_view(), name='schooladmin-detail'),

     # pour la documentation de l'API avec Swagger et Redoc
    path('swagger(<format>\.json|\.yaml)', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),



    
]




