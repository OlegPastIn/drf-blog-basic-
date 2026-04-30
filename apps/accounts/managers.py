from django.contrib.auth.base_user import BaseUserManager
from django.core.validators import validate_email
from django.core.exceptions import ValidationError


class CustomUserManager(BaseUserManager):
    def validate_user(self, username, email, password):
        if not username:
            raise ValueError('Username is required.')

        if email:
            email = self.normalize_email(email)
            try:
                validate_email(email)
            except ValidationError:
                raise ValueError('Email is invalid.')
        else:
            raise ValueError('Email is required.')

        if not password:
            raise ValueError('Password is required.')

    def create_user(self, username, email, password, **extra_fields):
        self.validate_user(username, email, password)

        user = self.model(username=username, email=email, **extra_fields)

        user.set_password(password)
        user.save()
        return user

    def validate_superuser(self, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superusers must have is_staff=True')

        extra_fields.setdefault('is_active', True)
        if extra_fields.get('is_active') is not True:
            raise ValueError('Superusers must have is_active=True')

        return extra_fields

    def create_superuser(self, username, email, password, **extra_fields):
        extra_fields = self.validate_superuser(**extra_fields)
        user = self.create_user(username, email, password, **extra_fields)
        return user

