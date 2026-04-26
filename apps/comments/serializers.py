from rest_framework.serializers import ModelSerializer

from .models import Comment


class CreateCommentSerializer(ModelSerializer):
    class Meta:
        model = Comment
        fields = 'text',


class CommentListSerializer(ModelSerializer):
    class Meta:
        model = Comment
        fields = ('uuid', 'text', 'author', 'created_at')


class DetailCommentSerializer(ModelSerializer):
    class Meta:
        model = Comment
        fields = ('uuid', 'text', 'author', 'created_at', 'updated_at', 'is_hidden')

