from django.db import models
from django.urls import reverse
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.contrib.auth import get_user_model
from io import BytesIO
from PIL import Image
import sys


CATEGORY_CHOICES = [
    ("construction", "Qurilish texnikasi"),
    ("photo_video", "Foto / video texnika"),
    ("home", "Maishiy texnika"),
    ("other", "Boshqa"),
]


class Listing(models.Model):
    title = models.CharField(max_length=140)
    description = models.TextField()
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2)
    location = models.CharField(max_length=120, blank=True)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default="other")
    creator = models.ForeignKey(get_user_model(), null=True, blank=True, on_delete=models.SET_NULL, related_name="listings")
    owner_name = models.CharField(max_length=80)
    owner_phone = models.CharField(max_length=40, blank=True)
    owner_email = models.EmailField(blank=True)
    image1 = models.ImageField(upload_to="listing_images/", blank=True, null=True)
    image2 = models.ImageField(upload_to="listing_images/", blank=True, null=True)
    image3 = models.ImageField(upload_to="listing_images/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.title

    def get_absolute_url(self) -> str:
        return reverse("listing_detail", args=[self.pk])

    def save(self, *args, **kwargs):
        for attr in ["image1", "image2", "image3"]:
            img_field = getattr(self, attr)
            if img_field and hasattr(img_field, "file"):
                compressed = compress_image(img_field)
                setattr(self, attr, compressed)
        super().save(*args, **kwargs)


class UnavailableDate(models.Model):
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name="unavailable_dates")
    date = models.DateField()

    class Meta:
        unique_together = ("listing", "date")
        ordering = ["date"]

    def __str__(self) -> str:
        return f"{self.listing.title} blocked on {self.date}"


def compress_image(image_field, max_size=(1600, 1600), quality=70):
    image_field.file.seek(0)
    image = Image.open(image_field)
    if image.mode in ("RGBA", "P"):
        image = image.convert("RGB")
    image.thumbnail(max_size, Image.Resampling.LANCZOS)

    buffer = BytesIO()
    image.save(buffer, format="JPEG", optimize=True, quality=quality)
    buffer_size = buffer.tell()
    buffer.seek(0)

    filename = image_field.name.rsplit("/", 1)[-1]
    return InMemoryUploadedFile(
        buffer,
        image_field.field.name,
        filename,
        "image/jpeg",
        buffer_size,
        None,
    )
