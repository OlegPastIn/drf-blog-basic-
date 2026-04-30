from drf_spectacular.utils import extend_schema
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.utils import timezone

from apps.comments.models import Comment
from apps.blog.models import Post
from apps.comments.serializers import (CreateCommentSerializer, CommentListSerializer,
                                       DetailCommentSerializer)


class ListCreateCommentAPIView(APIView):
    @extend_schema(
        summary='Create a comment.',
        description='Creates a comment for post.',
        request=CreateCommentSerializer,
        responses=DetailCommentSerializer
    )
    def post(self, request, *args, **kwargs):
        post = get_object_or_404(Post, uuid=kwargs['uuid'])

        serializer = CreateCommentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        comment = serializer.save(author=request.user, post=post)
        return Response(data=DetailCommentSerializer(comment).data, status=status.HTTP_201_CREATED)

    @extend_schema(
        summary='Get a list of comments.',
        description='Get a list of comments for post.',
        responses=CommentListSerializer(many=True)
    )
    def get(self, request, *args, **kwargs):
        comments = Comment.objects.select_related('author', 'post').filter(
            post__uuid=kwargs['uuid'],
            is_hidden=False
        )
        serializer = CommentListSerializer(comments, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)


class DetailCommentAPIView(APIView):
    @extend_schema(
        summary='Get a detail comment.',
        description='Get a detail comment info.',
        responses=DetailCommentSerializer
    )
    def get(self, request, *args, **kwargs):
        comment = get_object_or_404(Comment, uuid=kwargs['uuid'])
        serializer = DetailCommentSerializer(comment)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary='Update a comment partial.',
        description='Update a comment partial.',
        request=CreateCommentSerializer,
        responses=DetailCommentSerializer
    )
    def patch(self, request, *args, **kwargs):
        comment = get_object_or_404(Comment, uuid=kwargs['uuid'])
        serializer = CreateCommentSerializer(comment, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        comment = serializer.save()
        return Response(data=DetailCommentSerializer(comment).data, status=status.HTTP_200_OK)

    @extend_schema(
        summary='Soft delete for post.',
        description='Soft delete for post.'
    )
    def delete(self, request, *args, **kwargs):
        comment = get_object_or_404(Comment, uuid=kwargs['uuid'])
        if comment.is_hidden:
            return Response(data={'message': 'Comment is already hidden.'},
                            status=status.HTTP_400_BAD_REQUEST)
        comment.is_hidden = True
        comment.hidden_at = timezone.now()
        comment.save()
        return Response(data={'message': 'Comment was hidden.'}, status=status.HTTP_200_OK)
