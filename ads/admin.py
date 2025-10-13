from django.contrib import admin

from ads.models import Ad, Review


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    """Класс администрирования позволяет контролировать отображение и поведение модели User
    в интерфейсе администратора"""

    # какие поля будут показаны в списке объектов
    list_display = (
        'id',
        'title',
    )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    """Класс администрирования позволяет контролировать отображение и поведение модели User
    в интерфейсе администратора"""

    # какие поля будут показаны в списке объектов
    list_display = ('id', 'ad', 'created_at')
