
from django.db import models
from django.contrib.auth.models import User


# USER PROFILE MODEL

class Profile(models.Model):

    ROLE_CHOICES = [
        ('Buyer', 'Buyer'),
        ('Creator', 'Creator'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='Buyer'
    )

    def __str__(self):
        return self.user.username


# PROJECT MODEL

class Project(models.Model):

    title = models.CharField(max_length=100)

    description = models.TextField()

    category = models.CharField(max_length=100)

    technology = models.CharField(max_length=100)

    price = models.IntegerField(default=0)

    creator = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='uploaded_projects'
    )

    def __str__(self):
        return self.title
