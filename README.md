# Pharmacy Inventory Management

This is a Software Engineering 2 project done individually.

## What This System Does

- Manages medicines, batches, and suppliers
- Tracks stock by batch with expiry monitoring
- Supports dispensing, sales, refunds, and invoicing
- Handles purchase orders and stock receiving
- Logs stock movements and activity history
- Provides role-based access (manager/admin/staff)

## Tech Stack

- Django 5.2.4
- Python 3.13
- MySQL
- Django templates + CSS + JavaScript

## Project Structure

- [manage.py](manage.py): Django command entrypoint
- [Pharmacy_Inventory/settings.py](Pharmacy_Inventory/settings.py): project settings
- [Pharmacy_Inventory/urls.py](Pharmacy_Inventory/urls.py): root URLs
- [base/models.py](base/models.py): database models and inventory logic
- [base/views.py](base/views.py): business workflows and page handlers
- [base/urls.py](base/urls.py): app routes
- [base/templates](base/templates): UI templates

## Quick Setup

## 1. Install dependencies

```bash
pip install django mysqlclient
```

## 2. Create database

```sql
CREATE DATABASE IF NOT EXISTS SoftEng2_InvementoryManagement
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

## 3. Configure DB connection

Edit [Pharmacy_Inventory/settings.py](Pharmacy_Inventory/settings.py) and set:

- NAME
- USER
- PASSWORD
- HOST
- PORT

Example block:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'SoftEng2_InvementoryManagement',
        'USER': 'root',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

## 4. Run migrations and server

```bash
python manage.py check
python manage.py migrate
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## Main Pages

- /dashboard/ - system overview
- /medicines/ - medicine master list
- /batches/ - stock batches
- /purchase-order/ - purchase orders
- /dispense/ - dispensing and sales
- /actual-inventory/ - inventory view
- /expiration-monitor/ - expiry view
- /transfer/ - stock transfer
- /refunds/ - refund workflow

## Common Issues

- MySQL connection error 10061:
  - Start MySQL service
  - Recheck DB credentials in [Pharmacy_Inventory/settings.py](Pharmacy_Inventory/settings.py)

- Missing table error 1146:
  - Run python manage.py migrate
  - If schema is corrupted, recreate DB and migrate again

- PO set to Received but stock not visible:
  - Ensure receive workflow created StockBatch and StockMovement records

## Notes

- For production, move secrets to environment variables.
- Use migrations for all schema changes.
