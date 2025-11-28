from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("listings", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="listing",
            name="image1",
            field=models.ImageField(blank=True, null=True, upload_to="listing_images/"),
        ),
        migrations.AddField(
            model_name="listing",
            name="image2",
            field=models.ImageField(blank=True, null=True, upload_to="listing_images/"),
        ),
        migrations.AddField(
            model_name="listing",
            name="image3",
            field=models.ImageField(blank=True, null=True, upload_to="listing_images/"),
        ),
    ]
