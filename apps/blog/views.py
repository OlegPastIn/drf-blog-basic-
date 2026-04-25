from drf_spectacular.utils import extend_schema
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.utils import timezone

from .models import Category, Tag, Post, PostStatus
from .serializers import CategorySerializer, TagSerializer, PostListSerializer, PostCreateSerializer, \
    PostDetailSerializer


class CategoryListCreateView(APIView):
    """
    LIST and POST operations for category.
    """
    serializer_class = CategorySerializer

    @extend_schema(
        summary='List of categories.',
        description='Shows list of all categories.',
        responses=CategorySerializer(many=True)
    )
    def get(self, request, *args, **kwargs):
        categories = Category.objects.all()
        serializer = self.serializer_class(categories, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)


    @extend_schema(
        summary='Creates a category.',
        description='Creates a category.',
        responses=CategorySerializer
    )
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CategoryDetailView(APIView):
    """
    GET/PATCH/DELETE operations for Category.
    """
    serializer_class = CategorySerializer

    @extend_schema(
        summary='Get a category.',
        description='Shows a detail about category with her uuid.',
        responses=CategorySerializer
    )
    def get(self, request, *args, **kwargs):
        category = get_object_or_404(Category, uuid=kwargs['uuid'])
        serializer = self.serializer_class(category)
        return Response(data=serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary='Update a category.',
        description='Updates a category, partial is possible.',
        request=CategorySerializer,
        responses=CategorySerializer
    )
    def patch(self, request, *args, **kwargs):
        category = get_object_or_404(Category, uuid=kwargs['uuid'])

        serializer = self.serializer_class(category, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary='Hard delete a category.',
        description='Hard deletes a category.',
        responses=dict
    )
    def delete(self, request, *args, **kwargs):
        category = get_object_or_404(Category, uuid=kwargs['uuid'])
        category.delete()
        return Response(data={'message': 'Category was deleted.'}, status=status.HTTP_200_OK)


class TagListCreateView(APIView):
    serializer_class = TagSerializer

    @extend_schema(
        summary='Create a tag.',
        description='Creates a tag.',
        request=TagSerializer,
        responses=TagSerializer
    )
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data, status=status.HTTP_201_CREATED)

    @extend_schema(
        summary='List of tags.',
        description='Shows a list of all tags.',
        responses=TagSerializer(many=True)
    )
    def get(self, request, *args, **kwargs):
        tags = Tag.objects.all()
        serializer = self.serializer_class(tags, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)


class TagDetailView(APIView):
    serializer_class = TagSerializer

    @extend_schema(
        summary='Get a tag.',
        description='Shows a detail tag with its uuid.',
        responses=TagSerializer
    )
    def get(self, request, *args, **kwargs):
        tag = get_object_or_404(Tag, uuid=kwargs['uuid'])
        serializer = self.serializer_class(tag)
        return Response(data=serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary='Update a tag.',
        description='Partial updates a tag.',
        request=TagSerializer,
        responses=TagSerializer
    )
    def patch(self, request, *args, **kwargs):
        tag = get_object_or_404(Tag, uuid=kwargs['uuid'])
        serializer = self.serializer_class(tag, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary='Delete a tag.',
        description='Deletes a tag by its uuid.'
    )
    def delete(self, request, *args, **kwargs):
        tag = get_object_or_404(Tag, uuid=kwargs['uuid'])
        tag.delete()
        return Response(data={'message': 'Tag was deleted.'}, status=status.HTTP_200_OK)


class PostListCreateView(APIView):
    @extend_schema(
        summary='Get a list of posts.',
        description='Shows a list of all published posts.',
        responses=PostListSerializer(many=True)
    )
    def get(self, request, *args, **kwargs):
        params = request.query_params
        filters = dict()
        category = params.get('category')
        tags = params.get('tags')
        if category:
            filters['category__slug'] = category
        if tags:
            filters['tags__slug'] = tags
        filters['status'] = params.get('status', PostStatus.PUBLISHED)

        posts = Post.objects.filter(**filters)
        serializer = PostListSerializer(posts, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary='Create a post.',
        description='Creates a post.',
        request=PostCreateSerializer,
        responses=PostDetailSerializer
    )
    def post(self, request, *args, **kwargs):
        serializer = PostCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        post = serializer.save()
        return Response(data=PostDetailSerializer(post).data, status=status.HTTP_201_CREATED)


class PostDetailView(APIView):
    @extend_schema(
        summary='Get a post.',
        description='Shows a post by its uuid',
        responses=PostDetailSerializer
    )
    def get(self, request, *args, **kwargs):
        post = get_object_or_404(Post, uuid=kwargs['uuid'], status=PostStatus.PUBLISHED)
        serializer = PostDetailSerializer(post)
        return Response(data=serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary='Update a post.',
        description='Updates a post partial.',
        request=PostCreateSerializer,
        responses=PostDetailSerializer
    )
    def patch(self, request, *args, **kwargs):
        post = get_object_or_404(Post, uuid=kwargs['uuid'])
        serializer = PostCreateSerializer(post, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        new_status = serializer.validated_data.get('status')
        post = serializer.save()

        if new_status and new_status != post.status:
            if new_status == PostStatus.HIDDEN:
                post.hidden_at = timezone.now()
                post.published_at = None

            elif new_status == PostStatus.PUBLISHED:
                post.published_at = timezone.now()
                post.hidden_at = None

            elif new_status == PostStatus.DRAFT:
                post.published_at = None
                post.hidden_at = None

        serializer.save()
        return Response(data=PostDetailSerializer(post).data, status=status.HTTP_200_OK)

    @extend_schema(
        summary='Delete a post.',
        description='Deletes a post softly.'
    )
    def delete(self, request, *args, **kwargs):
        post = get_object_or_404(Post, uuid=kwargs['uuid'])
        if post.status == PostStatus.HIDDEN:
            return Response(data={'message': 'Post is already hidden.'}, status=status.HTTP_400_BAD_REQUEST)
        post.hidden_at = timezone.now()
        post.status = PostStatus.HIDDEN
        post.published_at = None
        post.save()
        return Response(data={'message': 'Post was hidden.'}, status=status.HTTP_200_OK)
