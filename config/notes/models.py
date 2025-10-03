from django.db import models
from users.models import User

# Create your models here.
class Note(models.Model):
    title = models.CharField(
        max_length=100,
    )
    text = models.TextField()
    created_at = models.DateTimeField(
        auto_now_add=True,
    )
    updated_at = models.DateTimeField(
        auto_now=True,
    )
    author = models.ForeignKey(
        to=User,
        verbose_name='Author',
        on_delete=models.CASCADE,
        related_name='notes',
    )
    def __str__(self):
        return self.title

    class Meta:
        db_table = 'notes'