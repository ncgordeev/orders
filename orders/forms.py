from django import forms

from .models import Order


class OrderValidationMixin:
    """Общая валидация для всех форм заказа"""

    def clean(self):
        cleaned_data = super().clean()
        volume_type = cleaned_data.get("volume_type")

        if volume_type == "single":
            if not cleaned_data.get("description"):
                self.add_error(
                    "description", "Для единичного заказа необходимо указать описание"
                )
        elif volume_type == "multiple":
            if not cleaned_data.get("document"):
                self.add_error(
                    "document",
                    "Для множественного заказа необходимо прикрепить документ",
                )
            if not cleaned_data.get("quantity"):
                self.add_error(
                    "quantity",
                    "Для множественного заказа необходимо указать количество",
                )

        return cleaned_data


class OrderForm(OrderValidationMixin, forms.ModelForm):
    """Форма создания заказа"""

    class Meta:
        model = Order
        fields = ["name", "volume_type", "description", "document", "quantity"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Введите наименование заказа",
                }
            ),
            "volume_type": forms.Select(
                attrs={"class": "form-select", "id": "volume_type"}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Введите описание заказа",
                }
            ),
            "document": forms.FileInput(attrs={"class": "form-control"}),
            "quantity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                    "placeholder": "Укажите количество",
                }
            ),
        }


class OrderAdminForm(OrderValidationMixin, forms.ModelForm):
    """Форма заказа для админки"""

    class Meta:
        model = Order
        fields = "__all__"
