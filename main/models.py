from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager, AbstractBaseUser, PermissionsMixin


class UserManager(BaseUserManager):
    def create_user(self,username, email=None,password=None, **kwargs):
        
        if username is None:
            raise ValueError('Username kirirtish majburiy!')
        
        if email is None:
            raise ValueError('Email kirirtish majburiy!')
        
        email=self.normalize_email(email)
        
        user=self.model(username=username, email=email, **kwargs)
        user.set_password(password)
        
        user.save(using =self._db)
        
        return user
        
    
    def create_superuser(self,username, email=None,password=None, **kwargs):
        kwargs.setdefault('is_staff', True)
        kwargs.setdefault('is_superuser', True)
        
        return self.create_user(username, email,password, **kwargs)

class User(AbstractBaseUser, PermissionsMixin):
    username=models.CharField(max_length=100, unique=True)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=50)
    address=models.TextField()
    
    is_active=models.BooleanField(default=True)
    is_staff=models.BooleanField(default=False)
    is_superuser=models.BooleanField(default=False)
    
    objects=UserManager()

    
    USERNAME_FIELD='username'
    REQUIRED_FIELDS=['email', 'password']

    def __str__(self):
        return self.name

class Company(models.Model):
    name=models.CharField(max_length=100)
    address=models.CharField(max_length=200)
    
    
    def __str__(self):
        return self.name


class Employees(models.Model):
    fullname=models.CharField(max_length=100)
    company=models.ForeignKey('Company', related_name="employeess", on_delete=models.CASCADE)
    position=models.TextField()
    salary=models.PositiveIntegerField()
    
    def __str__(self):
        return self.fullname
    
    
    class Meta:
        db_table="employess"
        