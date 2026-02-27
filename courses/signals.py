from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from .models import Course

@receiver([post_save, post_delete], sender=Course)
def invalidate_course_cache(sender, instance, **kwargs):
    # Clear course list cache and admin stats
    # cache.delete_pattern is Redis specific, using clear() for LocMem compatibility
    cache.clear()
