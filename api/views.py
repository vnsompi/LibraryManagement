from .models import Book, Teacher, SchoolAdmin, Student
from .serializers import (
    BookSerializer,
    TeacherSerializer,
    SchoolAdminSerializer,
    StudentSerializer,
    UserRegistrationSerializer
)
from .permissions import BookPermission                
from rest_framework.permissions import IsAuthenticated 
from rest_framework.response import Response
from rest_framework import generics, viewsets
from rest_framework.views import APIView
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema


class Student_List(generics.ListCreateAPIView):
    # @swagger_auto_schema(operation_summary=" List of Students")
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    # permission_classes = [RoleBasedPermission]

    @swagger_auto_schema(operation_summary="Return a List of Students")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(operation_summary="Create a Student")
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

class Student_Detail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    # permission_classes = [RoleBasedPermission]

    @swagger_auto_schema(operation_summary="Retrieve a Student")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(operation_summary="Update a Student")
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)

    @swagger_auto_schema(operation_summary="Delete a Student")
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)

    @swagger_auto_schema(operation_summary="Retrieve a Teacher")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(operation_summary="Update a Teacher")
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)

    @swagger_auto_schema(operation_summary="Delete a Teacher")
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)


class Teacher_List(generics.ListCreateAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    # permission_classes = [RoleBasedPermission]

    @swagger_auto_schema(operation_summary="Return a List of Teachers")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(operation_summary="Create a Teacher")
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

class Teacher_Detail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    # permission_classes = [RoleBasedPermission]

    @swagger_auto_schema(operation_summary="Retrieve a Teacher")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(operation_summary="Update a Teacher")
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)

    @swagger_auto_schema(operation_summary="Delete a Teacher")
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)

class SchoolAdmin_List(generics.ListCreateAPIView):
    queryset = SchoolAdmin.objects.all()
    serializer_class = SchoolAdminSerializer
    # permission_classes = [RoleBasedPermission]
    @swagger_auto_schema(operation_summary="Return a List of School Admins")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)
    @swagger_auto_schema(operation_summary="Create a School Admin")
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

class SchoolAdmin_Detail(generics.RetrieveUpdateDestroyAPIView):
    queryset = SchoolAdmin.objects.all()
    serializer_class = SchoolAdminSerializer
    # permission_classes = [RoleBasedPermission]
    @swagger_auto_schema(operation_summary="Retrieve a School Admin")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)
    
    @swagger_auto_schema(operation_summary="Update a School Admin")
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)
    @swagger_auto_schema(operation_summary="Delete a School Admin")
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated, BookPermission]

    def perform_create(self, serializer):
        
        if hasattr(self.request.user, "schooladmin"):
            serializer.save(created_by=self.request.user.schooladmin)
        else:
            # Si ce n'est pas un schooladmin, par exemple un teacher
            return Response({"detail": "cette action est réservée aux School Admin"}, status=403)
            # serializer.save(created_by=None)  ou tu gères différemment

    @swagger_auto_schema(operation_summary="Return a List of Books")
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

class LoginView(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data,
                                           context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user_id': user.pk,
            'username': user.username,
            'role': user.role
        })
    @swagger_auto_schema(operation_summary="User Login to obtain Auth Token")
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)
      
class UserRegistrationView(generics.CreateAPIView):
    serializer_class = UserRegistrationSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(
                {"message": "Utilisateur créé avec succès"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @swagger_auto_schema(operation_summary="User Registration")
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)