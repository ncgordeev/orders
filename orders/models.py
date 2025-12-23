from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class Order(models.Model):
    """Модель заказа"""

    class VolumeTypes(models.TextChoices):
        SINGLE = "single", "Единичный"
        MULTIPLE = "multiple", "Множественный"

    class Status(models.TextChoices):
        CREATED = "created", "Создан"
        PROCESSING = "processing", "Обрабатываеся"
        ASSEMBLING = "assembling", "Собирается"
        DELIVERING = "delivering", "Доставляется"
        READY = "ready", "Готов"

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="orders",
        verbose_name="Пользователь",
    )
    number = models.CharField(
        max_length=20, unique=True, verbose_name="Номер заказа", editable=False
    )
    name = models.CharField(max_length=255, verbose_name="Наименование")
    volume_type = models.CharField(
        max_length=10,
        choices=VolumeTypes.choices,
        default=VolumeTypes.SINGLE,
        verbose_name="Объём заказа",
    )
    description = models.TextField(blank=True, verbose_name="Описание")
    document = models.FileField(
        upload_to="documents/", blank=True, null=True, verbose_name="Документ"
    )
    quantity = models.PositiveIntegerField(
        blank=True, null=True, verbose_name="Колличество"
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CREATED,
        verbose_name="Статус",
    )
    created_at = models.DateTimeField(
        blank=True, null=True, verbose_name="Дата создания"
    )
    ready_at = models.DateTimeField(
        blank=True, null=True, verbose_name="Дата готовности"
    )

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"
        ordering = ("-created_at",)

    def __str__(self):
        return f"Заказ #{self.number} - {self.name}"

    def save(self, *args, **kwargs):
        # Генерируем номер заказа при создании
        if not self.number:
            last_order = Order.objects.order_by("-id").first()
            last_num = int(last_order.number) if last_order else 0
            self.number = str(last_num + 1).zfill(6)

        # Заполняем дату готовности, если статус "Готов"
        if self.status == self.Status.READY and not self.ready_at:
            self.ready_at = self.ready_at or timezone.now()

        super().save(*args, **kwargs)
