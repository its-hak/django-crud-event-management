from django.conf import settings
from django.db import models

User = settings.AUTH_USER_MODEL

class Event(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    date = models.DateTimeField()
    location = models.CharField(max_length=255)

    owner = models.ForeignKey(
        User,
        related_name='owned_events',
        on_delete=models.CASCADE,
    )

    attendees = models.ManyToManyField(
        User,
        related_name='attending_events',
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']

    def __str__(self) -> str:
        return self.title
