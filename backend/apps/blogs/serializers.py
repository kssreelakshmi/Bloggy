from rest_framework import serializers
from .models import Blog, Hashtag


class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtag
        fields = ("id", "name")

class BlogCreateUpdateSerializer(serializers.ModelSerializer):
    hashtags = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=False
    )

    class Meta:
        model = Blog
        fields = (
            "title",
            "content",
            "cover_image",
            "status",
            "hashtags",
        )

    def create(self, validated_data):
        hashtag_names = validated_data.pop("hashtags", [])
        blog = Blog.objects.create(**validated_data)

        self._handle_hashtags(blog, hashtag_names)
        return blog

    def update(self, instance, validated_data):
        hashtag_names = validated_data.pop("hashtags", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        if hashtag_names is not None:
            instance.hashtags.clear()
            self._handle_hashtags(instance, hashtag_names)

        return instance

    def _handle_hashtags(self, blog, hashtag_names):
        for name in hashtag_names:
            normalized = name.strip().lower()
            hashtag, _ = Hashtag.objects.get_or_create(name=normalized)
            blog.hashtags.add(hashtag)

class BlogReadSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.full_name")
    hashtags = HashtagSerializer(many=True)

    class Meta:
        model = Blog
        fields = (
            "id",
            "title",
            "slug",
            "content",
            "author",
            "hashtags",
            "published_at",
        )

