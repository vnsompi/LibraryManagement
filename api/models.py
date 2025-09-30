from django.contrib.auth.models import BaseUserManager
from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.conf import settings
# Create your models here.



class User(AbstractUser):
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    ROLE_CHOICES = [
        ('school_admin', 'SchoolAdmin'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    ]
    
    phone_number = PhoneNumberField(region='CD')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    REQUIRED_FIELDS = ['email', 'phone_number', 'role']

# pour cree des utilisateurs
class UserManager(BaseUserManager):
    def create_user(self, username, email, phone_number, role, password=None):
        if not email:
            raise ValueError('Users must have an email address')
        if not phone_number:
            raise ValueError('Users must have a phone number')
        if role not in dict(User.ROLE_CHOICES):
            raise ValueError('Invalid role')

        email = self.normalize_email(email)
        user = self.model(
            username=username,
            email=email,
            phone_number=phone_number,
            role=role
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, phone_number, role='school_admin', password=None):
        user = self.create_user(username, email, phone_number, role, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


    def __str__(self):
        return self.username
    

    
objects = UserManager()




class SchoolAdmin(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    phone_number = PhoneNumberField(region='CD')
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)
    address = models.TextField()
    book = models.ManyToManyField('Book', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username


class Teacher(models.Model):
    class Meta:
        verbose_name = 'Teacher'
        verbose_name_plural = 'Teachers'

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = PhoneNumberField(region='CD')
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)
    specialization = models.CharField(max_length=100)
    address = models.TextField()
    book = models.ManyToManyField('Book', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username
    

class Student(models.Model):
    class Meta:
        verbose_name = 'Student'
        verbose_name_plural = 'Students'

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    gender = models.CharField(max_length=10, choices=SchoolAdmin.GENDER_CHOICES)
    phone_number = PhoneNumberField(region='CD')
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)
    address = models.TextField()
    date_of_birth = models.DateField()
    book = models.ManyToManyField('Book', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username
    

class Book(models.Model):
    class Meta:
        verbose_name = 'Book'
        verbose_name_plural = 'Books'

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField()
    number_of_pages = models.PositiveIntegerField()
    isbn = models.CharField(max_length=13, unique=True)
    published_date = models.DateField()
    IsAvailable = models.BooleanField(default=False)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='created_books')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
   

    def __str__(self):
        return f"{self.title} :  by  {self.author}"
