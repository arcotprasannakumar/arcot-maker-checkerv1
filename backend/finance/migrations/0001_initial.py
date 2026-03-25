# Generated manually for advance-based petty cash models.
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="Advance",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("reference", models.CharField(max_length=30, unique=True)),
                ("total_amount", models.DecimalField(decimal_places=2, max_digits=12)),
                ("spent_amount", models.DecimalField(decimal_places=2, default=0, max_digits=12)),
                ("balance_amount", models.DecimalField(decimal_places=2, default=0, max_digits=12)),
                ("status", models.CharField(choices=[("ACTIVE", "Active"), ("PARTIALLY_USED", "Partially Used"), ("EXHAUSTED", "Exhausted"), ("CLOSED", "Closed")], default="ACTIVE", max_length=20)),
                ("remarks", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("allocated_by", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="allocated_advances", to=settings.AUTH_USER_MODEL)),
                ("maker", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="advances", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Expense",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("reference", models.CharField(max_length=30, unique=True)),
                ("payable_to", models.CharField(max_length=255)),
                ("amount", models.DecimalField(decimal_places=2, max_digits=12)),
                ("category", models.CharField(max_length=255)),
                ("purpose", models.TextField()),
                ("payment_mode", models.CharField(max_length=50)),
                ("remarks", models.TextField(blank=True)),
                ("status", models.CharField(choices=[("DRAFT", "Draft"), ("SUBMITTED", "Submitted"), ("REVIEWED", "Reviewed"), ("APPROVED", "Approved"), ("BILL_SUBMITTED", "Bill Submitted"), ("CLOSED", "Closed"), ("REJECTED", "Rejected")], default="DRAFT", max_length=20)),
                ("bill_file", models.FileField(blank=True, null=True, upload_to="expense_bills/%Y/%m/%d/")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("submitted_at", models.DateTimeField(blank=True, null=True)),
                ("reviewed_at", models.DateTimeField(blank=True, null=True)),
                ("approved_at", models.DateTimeField(blank=True, null=True)),
                ("bill_submitted_at", models.DateTimeField(blank=True, null=True)),
                ("closed_at", models.DateTimeField(blank=True, null=True)),
                ("advance", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="expenses", to="finance.advance")),
                ("approved_by", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="expenses_to_approve", to=settings.AUTH_USER_MODEL)),
                ("maker", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="expenses", to=settings.AUTH_USER_MODEL)),
                ("reviewed_by", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="expenses_to_review", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="LedgerEntry",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("entry_type", models.CharField(choices=[("ADVANCE", "Advance"), ("SPEND", "Spend"), ("ADJUSTMENT", "Adjustment")], max_length=20)),
                ("amount", models.DecimalField(decimal_places=2, max_digits=12)),
                ("balance_after", models.DecimalField(decimal_places=2, max_digits=12)),
                ("note", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("advance", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="ledger_entries", to="finance.advance")),
                ("expense", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="ledger_entries", to="finance.expense")),
            ],
            options={"ordering": ["created_at", "id"]},
        ),
    ]
