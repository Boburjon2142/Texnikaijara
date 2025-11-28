from __future__ import annotations

from datetime import datetime
from typing import List

from django import forms

from .models import Listing


class ListingForm(forms.ModelForm):
    unavailable_dates_text = forms.CharField(
        required=False,
        label="Bo'sh bo'lmagan kunlar",
        help_text="Masalan: 2024-12-10, 2024-12-12 yoki har qatorga bitta sana.",
        widget=forms.Textarea(attrs={"rows": 3}),
    )

    class Meta:
        model = Listing
        fields = [
            "title",
            "description",
            "hourly_rate",
            "location",
            "category",
            "owner_name",
            "owner_phone",
            "owner_email",
            "image1",
            "image2",
            "image3",
        ]

    def clean_unavailable_dates_text(self) -> List[datetime.date]:
        raw = self.cleaned_data.get("unavailable_dates_text", "") or ""
        dates: list[datetime.date] = []
        for chunk in raw.replace(",", "\n").splitlines():
            piece = chunk.strip()
            if not piece:
                continue
            for fmt in ("%Y-%m-%d", "%d.%m.%Y"):
                try:
                    dates.append(datetime.strptime(piece, fmt).date())
                    break
                except ValueError:
                    continue
            else:
                raise forms.ValidationError(
                    "Sana formati noto'g'ri. Namuna: 2024-12-10 yoki 10.12.2024"
                )
        return dates

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = f"{existing} form-control".strip()
