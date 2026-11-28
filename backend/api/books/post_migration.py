import logging

from books.models import BookCategory, Category

logger = logging.getLogger(__name__)


def create_book_categries():
    created_count = 0
    for category_value, _ in BookCategory.choices:
        _, created = Category.objects.get_or_create(name=category_value)  # The category value (e.g., "science_fiction")
        if created:
            created_count += 1
    if created_count:
        logger.info("%s categories created", created_count)
