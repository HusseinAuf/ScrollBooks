import logging
import os
import uuid
from collections.abc import Iterable

from django.conf import settings
from django.template.loader import render_to_string
from django.utils.crypto import get_random_string

# Setup logging
logger = logging.getLogger(__name__)


def get_random_file_name(filename):
    # os.path.splitext() separate the file name from its extension in Python and return a tuple
    (filename, ext) = os.path.splitext(filename)
    return f"{uuid.uuid4()}{ext}"


def dynamic_exclude(model, fields_to_keep: Iterable[str] = (), extra_fields: Iterable[str] = ()):
    fields_set = set({"groups", "user_permissions"})
    fields_set = fields_set.union(extra_fields)
    fields_set = fields_set.difference(fields_to_keep)
    fields_to_exclude = filter(lambda field: hasattr(model, field), fields_set)
    return tuple(fields_to_exclude)


def dynamic_admin_readonly_fields(model, fields_to_keep: Iterable[str] = (), extra_fields: Iterable[str] = ()):
    fields_set = set({"id", "created", "modified"})
    fields_set = fields_set.union(extra_fields)
    fields_set = fields_set.difference(fields_to_keep)
    fields_to_mark_readonly = filter(lambda field: hasattr(model, field), fields_set)
    return tuple(fields_to_mark_readonly)


def generate_random_password(
    length=10,
    allowed_chars="abcdefghjkmnpqrstuvwxyz@#&*%!)(}{ABCDEFGHJKLMNPQRSTUVWXYZ23456789",
):
    return get_random_string(length, allowed_chars)


def generate_random_numbers(length_of_numbers):
    return get_random_string(length_of_numbers, allowed_chars="0123456789")


def render_to_string_global_context(template_name, context=None, request=None, using=None):
    """
    add general context to the template
    """
    if context is None:
        context = {}
    context = {**context, **settings.GLOBAL_CONTEXT}
    return render_to_string(template_name, context, request, using)


def is_running_tests():
    return "PYTEST_CURRENT_TEST" in os.environ


def get_object_or_none(model, **kwargs):
    try:
        return model.objects.get(**kwargs)
    except model.DoesNotExist:
        return None
