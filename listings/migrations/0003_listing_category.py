from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("listings", "0002_listing_images"),
    ]

    operations = [
        migrations.AddField(
            model_name="listing",
            name="category",
            field=models.CharField(
                choices=[
                    ("construction", "Qurilish texnikasi"),
                    ("photo_video", "Foto / video texnika"),
                    ("home", "Maishiy texnika"),
                    ("other", "Boshqa"),
                ],
                default="other",
                max_length=40,
            ),
        ),
    ]
