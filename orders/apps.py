from django.apps import AppConfig

from .utils import configure_admin_site


class OrdersConfig(AppConfig):
    name = "orders"


def ready(self):
    configure_admin_site()
