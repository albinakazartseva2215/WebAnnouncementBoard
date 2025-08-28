from django.core.validators import MinValueValidator
from django.db import models

class Ad(models.Model):
    """Класс модели объявления"""
    title = models.CharField(
        max_length=150,
        verbose_name='Название товара',
        help_text='Введите название товара',
    )
    price = models.IntegerField(
        verbose_name='Цена товара',
        help_text='Введите цену товара',
        blank=True,
        null=True,
    )
    description = models.TextField(
        verbose_name='Описание товара',
        help_text='Введите описание товара',
        validators=[MinValueValidator(0)],
        blank=True,
        null=True,
    )
    author = models.ForeignKey(
        'users.User',
        on_delete=models.SET_NULL,
        verbose_name='Автор объявления',
        help_text='Укажите автора объявления',
        blank=True,
        null=True,
        related_name='ads'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата и время создания объявления',
    )

    def __str__(self):
        """Строковое представление класса"""
        return self.title

    class Meta:
        """Meta класс, который задает конфигурационные параметры"""
        verbose_name = 'Объявление'
        verbose_name_plural = 'Объявления'
        ordering = ['-created_at']


class Review(models.Model):
    """Класс модели отзыва"""
    text = models.TextField(
        verbose_name='Текст отзыва',
        help_text='Введите текст отзыва',
    )
    author = models.ForeignKey(
        'users.User',
        on_delete=models.SET_NULL,
        verbose_name='Автор отзыва',
        help_text='Укажите автора отзыва',
        blank=True,
        null=True,
        related_name='reviews',
    )
    ad = models.ForeignKey(
        'ads.Ad',
        on_delete=models.CASCADE,
        verbose_name='Объявление, под которым оставлен отзыв',
        blank=True,
        null=True,
        help_text='Выберите объявление, к которому относится отзыв',
        related_name='reviews',
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата и время создания отзыва',
    )

    def __str__(self):
        """Строковое представление класса"""
        if self.ad:
            return f'Отзыв на объявление "{self.ad.title}" от {self.created_at.strftime("%d.%m.%Y")}'
        return f'Отзыв от {self.created_at.strftime("%d.%m.%Y")}'

    class Meta:
        """Meta класс, который задает конфигурационные параметры"""
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']
