from django.core.validators import RegexValidator
from django.db import models

hex_color = RegexValidator(r'^#[0-9A-Fa-f]{6}$', 'Escribe un color válido, por ejemplo #5F2BC9.')

def logo_path(instance, filename):
    return f'restaurants/{instance.slug}/logo/{filename}'

class Restaurant(models.Model):
    name = models.CharField('nombre', max_length=100)
    slug = models.SlugField('enlace', max_length=60, unique=True)
    logo = models.ImageField('logo', upload_to=logo_path, blank=True)
    primary_color = models.CharField('color principal', max_length=7, default='#5F2BC9', validators=[hex_color])
    secondary_color = models.CharField('color secundario', max_length=7, default='#0A7CC4', validators=[hex_color])
    subscription_until = models.DateField('suscripción hasta', null=True, blank=True)
    is_active = models.BooleanField('activo', default=True)
    created_at = models.DateTimeField('creado', auto_now_add=True)

    class Meta:
        verbose_name='restaurante'
        verbose_name_plural = 'restaurantes'
        ordering = ['name']

    def save(self, *args, **kwargs):
        self.slug = self.slug.lower()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name