import django_filters
from .models import Blog


class BlogFilter(django_filters.FilterSet):
    hashtag = django_filters.CharFilter(
        field_name="hashtags__name",
        lookup_expr="iexact"
    )

    class Meta:
        model = Blog
        fields = ["hashtag"]
