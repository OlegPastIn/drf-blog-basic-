from django.core.validators import MinLengthValidator
from django.db import models
from django.db.models import Manager
from uuid import uuid4

from apps.blog.models import Post
from apps.accounts.models import User


class Comment(models.Model):
    objects = Manager()

    post = models.ForeignKey(
        to=Post,
        verbose_name='Post',
        on_delete=models.CASCADE,
        related_name='comments'
    )
    author = models.ForeignKey(
        to=User,
        verbose_name='Author',
        on_delete=models.CASCADE,
        related_name='comments'
    )
    text = models.TextField(
        verbose_name='Text',
        validators=[MinLengthValidator(3)]
    )
    uuid = models.UUIDField(
        verbose_name='UUID',
        default=uuid4,
        editable=False,
        unique=True
    )
    is_hidden = models.BooleanField(
        verbose_name='Is hidden?',
        default=False
    )
    created_at = models.DateTimeField(
        verbose_name='Created at',
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        verbose_name='Updated at',
        auto_now=True
    )
    hidden_at = models.DateTimeField(
        verbose_name='Hidden at',
        blank=True,
        null=True
    )