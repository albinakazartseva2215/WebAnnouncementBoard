from django.contrib.auth.models import AbstractUser
from django.db import models
from rest_framework.exceptions import ValidationError


class User(AbstractUser):
    """Класс модели User"""

    ADMIN = 'admin'
    USER = 'user'

    STATUS_CHOICES = [
        (USER, 'пользователь'),
        (ADMIN, 'админ'),
    ]
    username = None
    first_name = models.CharField(
        max_length=150,
        verbose_name='Имя пользователя',
        blank=True,
        null=True,
        help_text='Введите имя пользователя',
    )
    last_name = models.CharField(
        max_length=150,
        verbose_name='Фамилия пользователя',
        blank=True,
        null=True,
        help_text='Введите фамилию пользователя',
    )
    phone = models.CharField(
        max_length=35,
        verbose_name='Телефон',
        blank=True,
        null=True,
        help_text='Введите номер телефона',
    )
    email = models.EmailField(unique=True, verbose_name='Email')
    role = models.CharField(
        max_length=12,
        choices=STATUS_CHOICES,
        default=USER,
        verbose_name='Роль пользователя',
    )
    image = models.ImageField(
        upload_to='photos/',
        verbose_name='Аватарка',
        blank=True,
        null=True,
        help_text='Загрузите аватарку',
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        """Meta класс, который задает конфигурационные параметры"""

        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def clean(self):
        """Валидация роли пользователя"""
        if self.role not in dict(self.STATUS_CHOICES):
            raise ValidationError({'role': 'Указана недопустимая роль пользователя'})

    def __str__(self):
        """Строковое представление класса"""
        return self.email

    # @property
    # def is_admin(self):
    #     """Проверка, является ли пользователь администратором"""
    #     return self.role == self.ADMIN or self.is_superuser
    #
    # @property
    # def is_user(self):
    #     return self.role == self.USER
