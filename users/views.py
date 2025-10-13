from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from rest_framework import status
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from config import settings
from users.models import User
from users.serializers import UserSerializer


class UserCreateAPIView(CreateAPIView):
    """Класс предназначен для обработки запросов на создание нового пользователя"""

    serializer_class = UserSerializer
    queryset = User.objects.all()
    permission_classes = (AllowAny,)

    def perform_create(self, serializer):
        # Создаёт экземпляр User из валидных данных, принудительно устанавливает is_active=True
        user = serializer.save()
        user.set_password(serializer.validated_data['password'])
        user.is_active = True
        user.save()


class CustomPasswordResetView(APIView):
    """Класс отвечает за обработку запроса на сброс пароля.
    Пользователь отправляет свой email, и если такой email существует в базе,
    то на него отправляется письмо со ссылкой для сброса пароля."""

    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')

        if not email:
            return Response({'error': 'Email обязателен'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            # Cообщаем, что пользователь не существует
            return Response({'message': 'Пользователь с таким email не существует'}, status=status.HTTP_200_OK)

        # Генерируем токен и uid
        token = default_token_generator.make_token(user)
        uid = urlsafe_base64_encode(force_bytes(user.pk))

        # Создаем ссылку для сброса пароля
        reset_url = f'{settings.FRONTEND_URL}/reset-password/{uid}/{token}/'

        # Отправляем email
        subject = 'Сброс пароля'
        message = f'Для сброса пароля перейдите по ссылке: {reset_url})'

        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email], fail_silently=False, html_message=message)

        return Response({'message': 'Инструкции по сбросу пароля были отправлены'}, status=status.HTTP_200_OK)


class CustomPasswordResetConfirmView(APIView):
    """Класс отвечает за подтверждение сброса пароля.
    Пользователь переходит по ссылке из письма (которая содержит uid и token)
    и отправляет POST-запрос с новым паролем, uid и token. Если uid и token валидны,
    то пароль пользователя меняется на новый."""

    permission_classes = [AllowAny]

    def post(self, request):
        uid = request.data.get('uid')
        token = request.data.get('token')
        new_password = request.data.get('new_password')

        if not all([uid, token, new_password]):
            return Response({'error': 'Все поля обязательны для заполнения'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            # Декодируем uid и получаем пользователя
            uid = force_str(urlsafe_base64_decode(uid))
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            user = None

        if user is not None and default_token_generator.check_token(user, token):
            # Устанавливаем новый пароль
            user.set_password(new_password)
            user.save()
            return Response({'message': 'Пароль успешно изменен'}, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Неверная ссылка для сброса пароля'}, status=status.HTTP_400_BAD_REQUEST)
