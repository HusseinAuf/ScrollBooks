from typing import ClassVar

from django.db.models import Q
from django_filters.rest_framework import FilterSet, filters

from users.models import User


class UserFilter(FilterSet):
    is_author = filters.BooleanFilter(method="is_author_filter", label="Is Author")
    search = filters.CharFilter(method="search_filter", label="Search")

    class Meta:
        model = User
        fields: ClassVar[dict[str, list[str]]] = {}

    def is_author_filter(self, queryset, name, value):
        if not value:
            return queryset.filter(author__isnull=True)
        return queryset.filter(author__isnull=False)

    def search_filter(self, queryset, name, value: str):
        if not value:
            return queryset
        return queryset.filter(Q(email__icontains=value) | Q(name__icontains=value))
