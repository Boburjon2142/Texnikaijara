from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Listing",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=140)),
                ("description", models.TextField()),
                ("hourly_rate", models.DecimalField(decimal_places=2, max_digits=8)),
                ("location", models.CharField(blank=True, max_length=120)),
                ("owner_name", models.CharField(max_length=80)),
                ("owner_phone", models.CharField(blank=True, max_length=40)),
                ("owner_email", models.EmailField(blank=True, max_length=254)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "ordering": ["-created_at"],
            },
        ),
        migrations.CreateModel(
            name="UnavailableDate",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("date", models.DateField()),
                (
                    "listing",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="unavailable_dates", to="listings.listing"),
                ),
            ],
            options={
                "ordering": ["date"],
                "unique_together": {("listing", "date")},
            },
        ),
    ]
