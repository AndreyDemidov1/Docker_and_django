from django.db import models
from django.urls import reverse

class Category(models.Model):
    TYPE_CHOICES = [
        ('soft', 'Мягкая мебель'),
        ('case', 'Корпусная мебель'),
    ]
    name = models.CharField(max_length=100, verbose_name="Название категории")
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='case', verbose_name="Тип мебели")

    class Meta:
        #unique_together = ('name', 'type')
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return f"{self.name} ({self.get_type_display()})"

class Furniture(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название предмета")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items', verbose_name="Категория")
    description = models.TextField(verbose_name="Описание", blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    # 3D модель
    model_file = models.FileField(upload_to='furniture_3d/', verbose_name="3D модель (gltf/glb)", blank=True, null=True)
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True, verbose_name="Превью")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('furniture:detail', args=[str(self.id)])

    class Meta:
        verbose_name = "Предмет мебели"
        verbose_name_plural = "Предметы мебели"
        ordering = ['-created_at']
