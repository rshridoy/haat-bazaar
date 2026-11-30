from django.db import migrations


class Migration(migrations.Migration):
    # Joins the security-cache branch (0008_security_cache_table) with the product/order branch
    # (0008_product_photos .. 0014_order_email), which both started from 0007.
    dependencies = [
        ('shop', '0008_security_cache_table'),
        ('shop', '0014_order_email'),
    ]

    operations = []
