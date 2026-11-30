
from django.db import models
from django.contrib.auth.models import User


class Workshop(models.Model):
    title = models.CharField(max_length=200)
    speaker_name = models.CharField(max_length=100)
    session_date = models.DateTimeField()
    venue = models.CharField(max_length=200)
    seat_limit = models.PositiveIntegerField()
    description = models.TextField()
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.title

class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    profile_image = models.ImageField(
        default='default.jpg',
        upload_to='profile_images'
    )

    def __str__(self):
        return f'{self.user.username} Profile'
