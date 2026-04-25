from uuid import uuid4

from rest_framework import serializers

from apps.blog.models import (Category, Tag,
                              PostStatus, Post)


class CategorySerializer(serializers.Serializer):
    """
    Serializer for GET/POST/DELETE/PATCH categories operations
    """
    class Meta:
        model = Category,
        fields = ['name', 'slug', 'uuid']


class TagSerializer(serializers.Serializer):
    class Meta:
        model = Tag,
        fields = ['name', 'slug', 'uuid']


class PostListSerializer(serializers.Serializer):
    category = CategorySerializer()
    tags = TagSerializer(many=True)
    class Meta:
        model = Post
        fields = ['uuid', 'title', 'slug', 'status', 'category', 'tags', 'created_at']


class PostCreateSerializer(serializers.Serializer):
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all()
    )
    tags = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        many=True,
        required=False
    )

    class Meta:
        model = Post
        fields = ['title', 'slug', 'text', 'status', 'category', 'tags']

    def create(self, validated_data):
        tags = validated_data.pop('tags', None)
        post = Post.objects.create(**validated_data)
        post.tags.set(tags)
        return post

    def update(self, instance, validated_data):
        tags = validated_data.pop('tags', None)
        for key, value in validated_data.items():
            setattr(instance, key, value)

        instance.save()

        if tags is not None:
            instance.tags.set(tags)
        return instance



class PostDetailSerializer(serializers.Serializer):
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = [
            'uuid', 'title', 'slug', 'text', 'status',
            'category', 'tags',
            'created_at', 'updated_at', 'published_at', 'hidden_at'
        ]
