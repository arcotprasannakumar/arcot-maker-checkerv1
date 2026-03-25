from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("finance", "0003_expense_fields"),
    ]

    operations = [
        migrations.AddField(
            model_name="expense",
            name="rejection_reason",
            field=models.TextField(blank=True),
        ),
    ]
