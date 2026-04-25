from django.db.models import manager


class GetOrNoneManager(manager.Manager):
    """
    Simple way to try except construction.
    """
    def get_or_none(self, *args, **kwargs):
        try:
            return self.get(**kwargs)
        except self.model.DoesNotExist:
            return None