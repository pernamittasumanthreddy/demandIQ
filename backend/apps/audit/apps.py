from django.apps import AppConfig

class AuditConfig(AppConfig):
    """Class `AuditConfig` implementation."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.audit'
    verbose_name = 'Audit & Compliance'
