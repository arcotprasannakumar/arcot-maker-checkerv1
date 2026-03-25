from django.db import migrations, models
import django.utils.timezone


class Migration(migrations.Migration):
    dependencies = [
        ("finance", "0002_auditlog"),
    ]

    operations = [
        migrations.AddField(
            model_name="expense",
            name="amount_in_words",
            field=models.CharField(blank=True, max_length=255),
        ),
        migrations.AddField(
            model_name="expense",
            name="expense_date",
            field=models.DateField(default=django.utils.timezone.localdate),
        ),
        migrations.AddField(
            model_name="expense",
            name="transaction_reference",
            field=models.CharField(blank=True, max_length=100),
        ),
    ]
