from rest_framework import serializers
from .models import Book, User, SchoolAdmin, Teacher, Student
from rest_framework import serializers, generics
from django.contrib.auth import get_user_model
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate

User = get_user_model()

class BookSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField() 
    class Meta:
        model = Book
        fields = ['id', 'title', 'author','number_of_pages','isbn','published_date','created_by', 'created_at', 'updated_at']

        read_only_fields = ['created_by', 'created_at', 'updated_at']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'phone_number']


class SchoolAdminSerializer(serializers.ModelSerializer):
    book = serializers.StringRelatedField(many=True)
    user = UserSerializer()

    class Meta:
        model = SchoolAdmin
        fields = ['id','user','profile_picture' ,'gender' ,'book','created_at', 'updated_at']


class TeacherSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    book = serializers.StringRelatedField(many=True)
    

    class Meta:
        model = Teacher
        fields = ['id', 'user','book','specialization' ,'created_at', 'updated_at']


class StudentSerializer(serializers.ModelSerializer):
    book = serializers.StringRelatedField(many=True) 
    user = UserSerializer()

    class Meta:
        model = Student
        fields = ['id', 'user','book','date_of_birth' ,'created_at', 'updated_at']



# pour le User Registration concernant le Login 
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(username=data['username'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Nom d’utilisateur ou mot de passe invalide")
        return user

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone_number', 'role', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            phone_number=validated_data['phone_number'],
            role=validated_data['role'],
            password=validated_data['password']
        )
        return user

