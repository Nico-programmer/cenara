from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager as DjangoUserManager

from django.db import models

class UserManager(DjangoUserManager):
    def get_by_natural_key(self, username):
        return super().get_by_natural_key(username.lower())

class User(AbstractUser):
    objects = UserManager()

    restaurant = models.ForeignKey('restaurants.Restaurant', on_delete=models.PROTECT, null=True, blank=True, related_name='users')

    def save(self, *args, **kwargs):
        self.username = self.username.lower()
        super().save(*args, **kwargs)

    def has_role(self, *roles):
        return self.roles.filter(role__in=roles).exists()

class UserRole(models.Model):
    class Role(models.TextChoices):
        ADMIN = 'admin', 'Administrador'
        CASHIER = 'cashier', 'Cajero'
        WAITER = 'waiter', 'Mesero'
        KITCHEN = 'kitchen', 'Cocina'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='roles')
    role = models.CharField(max_length=20, choices=Role.choices)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'role'], name='unique_user_role'),
        ]

    def __str__(self):
        return f'{self.user.username}: {self.get_role_display()}'