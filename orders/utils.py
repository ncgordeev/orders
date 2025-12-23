from django.contrib import admin


def configure_admin_site():
    """Настройка заголовков админ-панели"""
    admin.site.site_header = "Система заказов"
    admin.site.site_title = "Админ-панель"
    admin.site.index_title = "Управление"
