from django.apps import AppConfig

class CatalogConfig(AppConfig):
    """Class `CatalogConfig` implementation."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.catalog'
    verbose_name = 'Product Catalog'
