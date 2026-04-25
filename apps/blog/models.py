from django.db import models
from uuid import uuid4
from .managers import GetOrNoneManager

class Category(models.Model):
    """
    Represents a category for post.
    """
    objects = GetOrNoneManager

    name = models.CharField(
        verbose_name='Name',
        max_length=100,
        unique=True
    )
    slug = models.SlugField(
        verbose_name='Slug',
        max_length=120,
        unique=True
    )
    uuid = models.UUIDField(
        verbose_name='UUID',
        default=uuid4,
        editable=False,
        unique=True
    )

    def __str__(self):
        return self.name


class Tag(models.Model):
    """
    Represents a tag for post.
    """
    objects = GetOrNoneManager()

    name = models.CharField(
        verbose_name='Name',
        max_length=50,
        unique=True
    )
    slug = models.SlugField(
        verbose_name='Slug',
        max_length=70,
        unique=True
    )
    uuid = models.UUIDField(
        verbose_name='UUID',
        default=uuid4,
        editable=False,
        unique=True
    )

    def __str__(self):
        return self.name


class PostStatus(models.TextChoices):
    """
    Represents a post status. Submodel for Post model.
    """
    DRAFT = 'draft', 'Draft'
    PUBLISHED = 'published', 'Published'
    HIDDEN = 'hidden', 'Hidden'


class Post(models.Model):
    """
    Represents user post.
    """
    objects = GetOrNoneManager

    title = models.CharField(
        verbose_name='Title',
        max_length=180
    )
    slug = models.SlugField(
        verbose_name='Slug',
        max_length=200,
    )
    uuid = models.UUIDField(
        verbose_name='UUID',
        default=uuid4,
        editable=False,
        unique=True
    )
    text = models.TextField(
        verbose_name='Text'
    )
    status = models.CharField(
        verbose_name='Status',
        max_length=20,
        choices=PostStatus.choices,
        default=PostStatus.DRAFT
    )
    category = models.ForeignKey(
        verbose_name='Category',
        to=Category,
        on_delete=models.PROTECT,
        related_name='posts'
    )
    tags = models.ManyToManyField(
        verbose_name='Tags',
        to=Tag,
        related_name='posts',
        blank=True
    )
    created_at = models.DateTimeField(
        verbose_name='Created at',
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        verbose_name='Updated at',
        auto_now=True
    )
    published_at = models.DateTimeField(
        verbose_name='Published at',
        null=True,
        blank=True
    )
    hidden_at = models.DateTimeField(
        verbose_name='Hidden at',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.title
