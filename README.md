# Texnika ijarasi (Django + Bootstrap)

Jihozlarni soatiga ijaraga berish platformasi. Har bir e'lon uchun narx, aloqa ma'lumoti, joylashuv va band kunlar ko'rsatiladi. Detal sahifasida butun oydagi bo'sh/band kunlar interaktiv kalendar ko'rinishida chiqadi; foydalanuvchi bo'sh kunni bosib egaga murojaat qilishi mumkin.

## Tezkor ishga tushirish
```bash
cd rental_platform
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata listings/fixtures/sample_data.json  # ixtiyoriy namunaviy ma'lumot
python manage.py runserver
```

Keyin brauzerdan `http://127.0.0.1:8000/` manziliga o'ting.

### Muammo: `no such table: listings_listing`
`python manage.py migrate` bajarilmagan. Yechim:
```bash
cd rental_platform
.venv\\Scripts\\activate  # yoki source .venv/bin/activate (Linux)
python manage.py migrate
```

## Asosiy imkoniyatlar
- Asosiy sahifada barcha e'lonlar va qidiruv (nom, tavsif, joylashuv bo'yicha).
- E'lon qo'shish formasi: sarlavha, tavsif, soatlik narx, joylashuv, aloqa (ism, telefon/email) hamda ishlatilmaydigan sanalar ro'yxati (YYYY-MM-DD yoki 10.12.2024 ko'rinishida).
- Detal sahifada aloqa ma'lumotlari va oylik kalendar: band kunlar qizil, bo'sh kunni bosganda modal oynada sana va aloqa linklari ochiladi (mailto/tel).

## Tuzilma
- `manage.py` — Django komandalarini ishga tushirish.
- `rental_platform/settings.py` — asosiy sozlamalar (SQLite, statik va shablonlar).
- `listings/models.py` — `Listing` va `UnavailableDate` modellari.
- `listings/forms.py` — e'lon formasi va band sanalarni matndan parsing.
- `listings/views.py` — ro'yxat, detal va e'lon qo'shish sahifalari.
- `templates/` — bazaviy va sahifa shablonlari.
- `static/css/style.css` — kalendar va umumiy UI stillari.
- `listings/fixtures/sample_data.json` — namuna e'lonlar va band sanalar.

## Foydali komandalar
- Admin panel: `python manage.py createsuperuser`, so'ng `http://127.0.0.1:8000/admin/`.
- Statik fayllarni yig'ish (production): `python manage.py collectstatic`.

## PythonAnywhere uchun qisqa qo'llanma
1) Fayllarni `~/texno/rental_platform` kabi joyga yuklang.
2) Virtualenv yaratish:
```bash
cd ~/texno/rental_platform
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
3) Migratsiya va (ixtiyoriy) namuna ma'lumot:
```bash
python manage.py migrate
python manage.py loaddata listings/fixtures/sample_data.json
python manage.py collectstatic --noinput
```
4) PythonAnywhere Web panelida:
   - WSGI faylida projekt yo'lini qo'shing:
     ```python
     import sys, os
     path = os.path.expanduser('~/texno/rental_platform')
     if path not in sys.path:
         sys.path.append(path)
     os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rental_platform.settings')
     from django.core.wsgi import get_wsgi_application
     application = get_wsgi_application()
     ```
   - Virtualenv yo'li: `~/texno/rental_platform/.venv`
   - Static: URL `/static/`, path `~/texno/rental_platform/staticfiles`
5) Domain sozlamalari: muhiti uchun
```bash
export DJANGO_ALLOWED_HOSTS=yourusername.pythonanywhere.com,127.0.0.1,localhost
export DJANGO_CSRF_TRUSTED_ORIGINS=https://yourusername.pythonanywhere.com
```
   Bularni `.env` yoki PA "Environment variables" bo'limida qo'shing.
