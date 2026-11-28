import logging

from django.conf import settings

from users.models import User

logger = logging.getLogger(__name__)


def create_superuser():
    if User.objects.filter(email=settings.DJANGO_SUPERUSER_EMAIL).exists():
        return
    User.objects.create_superuser(
        email=settings.DJANGO_SUPERUSER_EMAIL,
        password=settings.DJANGO_SUPERUSER_PASSWORD,
    )
    logger.info("Superuser created")
