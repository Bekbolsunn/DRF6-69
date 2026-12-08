from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_otp_mail(email, code, user_id):
    print("Отправка...")

    send_mail(
        "Регистрация",
        f"Вот ваш одноразовый код: {code} и ваш id: {user_id}",
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False,
    )

    print("Отправлено.")
    return "Ok"


@shared_task
def delete_unactive_users():
    from users.models import CustomUser
    deleted = CustomUser.objects.filter(is_active=False).delete()
    return f"Deleted objects: {deleted}"
