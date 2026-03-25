# The Generics Pharmacy Inventory Management System

A Django-based pharmacy inventory and sales platform for managing medicine catalog, stock batches, dispensing, transfer, purchase orders, refunds, notifications, and reporting.

## Project Statement

This is a Software Engineering 2 project and was done individually.

## Purpose

This system was built to support day-to-day pharmacy operations with end-to-end workflows:

- Medicine management with pricing and categorization
- Batch-based inventory with expiry tracking
- Dispensing and sales with discounts and payment validation
- Stock transfer and movement audit trail
- Purchase order lifecycle and receiving
- Refund process with approval flow
- Expiration monitoring and stock health visibility
- Role-based access and activity logging
- Notification support for operational alerts

## Tech Stack

- Backend: Django 5.2.4
- Language: Python 3.13
- Database: MySQL (configured in settings)
- Frontend: Django templates, CSS, JavaScript
- Authentication: Django auth with custom role mapping via Employee/Role models

## Repository Structure

- manage.py: Django entrypoint for management commands
- Pharmacy_Inventory/: Django project configuration (settings, urls, wsgi, asgi)
- base/: Main application containing models, views, forms, routes, templates, static assets
- base/migrations/: Database schema history
- base/templates/: UI templates grouped by feature
- base/static/: Feature CSS and JavaScript assets
- EXPIRY_STATUS_IMPLEMENTATION.md: Expiry status feature documentation
- NOTIFICATION_SYSTEM.md: Notification feature documentation

## Core Feature Modules

### 1. Authentication and User Administration

- Login/logout and registration
- Account and password update flows
- User blocking/unblocking
- Employee-role based permission behavior (Manager/Admin vs Staff)

### 2. Medicine Master Data

- Create, update, and soft-delete medicines
- Category and product type support
- Price update tracking through PriceHistory

### 3. Batch Inventory Management

- Stock is tracked per batch (with location, received date, manufactured date, expiry date)
- Supports front/store shelf and back/stock room logic
- Supports recalled and soft-deleted batch states
- FIFO operations are integrated for sales and transfers

### 4. Dispensing and Sales

- Multi-item dispense workflow
- Unit-level conversion (box, pack, piece)
- Discount and final amount calculation
- Cash received/change handling
- Invoice rendering and movement linkage

### 5. Stock Movements and Auditability

- Every significant stock action creates StockMovement records
- Reasons include sale, transfer, expired, damaged, returned, adjustment
- Activity logs capture user actions for traceability

### 6. Transfer Workflow

- FIFO transfer out by medicine and requested quantity
- Destination branch metadata in transfer remarks
- Auto updates source batch quantities and creates movement logs

### 7. Purchase Order Workflow

- Purchase order creation with multiple medicine lines
- Status progression (Draft, Ordered, In Delivery, Received, Cancelled)
- Supplier support
- Receiving logic that creates stock batches and movement records
- Quantity received tracking per line

### 8. Refund Workflow

- Refund creation from sales with reason and optional references
- Pending/Approved approval lifecycle
- Inventory reversal on refund processing

### 9. Expiration Monitoring

- Batch status indicators (Expired, Near Expiry, Good)
- Date-threshold logic exposed in views and templates
- Expired stock processing support

### 10. Notification System

- Role-targeted notification generation for managers/admins
- Unread count in context processor for global UI display
- Notification list, mark-read, mark-all-read, and delete actions

## Detailed Code Walkthrough

## A. Configuration Layer

### Pharmacy_Inventory/settings.py

Responsibilities:

- Registers installed apps and middleware
- Configures template directories and context processors
- Configures MySQL connection details
- Sets timezone to Asia/Manila
- Configures static handling

Important notes:

- Database credentials are currently hardcoded for development convenience
- For production, credentials should be moved to environment variables

### Pharmacy_Inventory/urls.py

Responsibilities:

- Project-level URL composition
- Delegates route handling to the base app

### manage.py

Responsibilities:

- Loads DJANGO_SETTINGS_MODULE
- Executes CLI commands such as runserver, migrate, createsuperuser

## B. Domain and Data Layer

### base/models.py

This file contains the domain model backbone.

Key groups:

1. Soft-delete infrastructure
- SoftDeleteModel and SoftDeleteManager provide hidden-by-default deleted rows

2. User and role domain
- Role, Employee, EmployeeDesignation
- Decouples authentication identity from organization role assignment

3. Sales domain
- Sale and SaleLineItem models track transactions and line details
- DiscountType and PaymentMethod are configurable catalogs

4. Inventory domain
- StockBatch stores physical stock in location-aware batches
- StockMovement stores immutable movement history for audit
- Helper methods implement FIFO deduction and stock adjustments

5. Operations domain
- Ordering and OrderedProduct for customer ordering flow
- Supplier, PurchaseOrder, and PurchaseOrderLine for procurement flow
- Refund for sales reversal and approval lifecycle

6. Observability domain
- ActivityLog captures user actions
- Notification stores user-specific alerts

## C. Application Logic Layer

### base/views.py

This is the main orchestration layer and currently includes:

- Authentication/account views
- Dashboard and activity views
- Medicine CRUD and modal flows
- Batch CRUD, receive, recall, expired stock processing
- Dispense and invoice flows
- Refund create/list/detail/approve flows
- Transfer workflow
- Inventory and expiration reporting pages
- Ordering workflow endpoints
- Purchase order list/create/update/delete/status routes
- Notification pages and actions

Behavior highlights:

- Uses class-based and function-based views together
- Uses queryset filters to enforce soft-delete and operational constraints
- Records stock movement and activity logs in write operations
- Provides JSON endpoints for modal and AJAX support

## D. Form Layer

### base/forms.py

Contains reusable forms such as:

- MedicineForm
- StockTransferForm
- Other domain-specific forms used in views

The project also defines some inline forms in views.py for modal workflows.

## E. Routing Layer

### base/urls.py

Feature groups in routing:

- Landing/auth/account
- Users and role-sensitive pages
- Medicines and batches
- Sales, refunds, reports, invoices
- Transfer, inventory, expiration
- Ordering
- Purchase order
- Notifications

## F. Presentation Layer

### base/templates/

Organized by feature folders:

- dashboard/
- medicine/
- sales/
- ordering/
- notifications/
- transfer/
- registration/
- shared/

Templates combine server-rendered context with targeted JavaScript enhancements.

### base/static/

Contains style and script assets grouped by feature area:

- dashboard styles
- medicine workflow scripts
- landing page styles
- registration styles

## Important Business Rules Implemented

- FIFO stock consumption for dispensing and transfer
- Expiry status categorization with threshold logic
- Role checks for management-sensitive actions
- Purchase-order receive creates stock impact artifacts
- Refund approval path with traceable actor and timestamps
- Movement records for inventory transparency

## Setup Guide (Local Development)

## Prerequisites

- Python 3.13+
- MySQL Server
- pip

## 1. Clone and open project

- Open this folder in VS Code

## 2. Install dependencies

Run:

```bash
pip install django mysqlclient
```

## 3. Configure database

This project uses MySQL by default.

### 3.1 Create the database in MySQL

Run these SQL commands in MySQL client or MySQL Workbench:

```sql
CREATE DATABASE IF NOT EXISTS SoftEng2_InvementoryManagement
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### 3.2 Open settings file

Edit this file:

- Pharmacy_Inventory/settings.py

Look for the DATABASES block and update values as needed:

```python
DATABASES = {
	'default': {
		'ENGINE': 'django.db.backends.mysql',
		'NAME': 'SoftEng2_InvementoryManagement',
		'USER': 'root',
		'PASSWORD': 'ImongMAMA123',
		'HOST': 'localhost',
		'PORT': '3306',
	}
}
```

### 3.3 Change database name/password (optional)

If you want to use a different database name or password, change:

- NAME -> your database name
- PASSWORD -> your MySQL password

Example:

```python
'NAME': 'MyCustomDB',
'PASSWORD': 'my_new_password',
```

If you change NAME, make sure that exact database exists in MySQL before running migrations.

### 3.4 Test connection and apply schema

After editing settings, run:

```bash
python manage.py check
python manage.py migrate
```

If these commands pass, your database connection is working.

## 4. Run migrations

```bash
python manage.py migrate
```

## 5. Create superuser (optional)

```bash
python manage.py createsuperuser
```

## 6. Run server

```bash
python manage.py runserver
```

Open:

- http://127.0.0.1:8000/

## Suggested Developer Workflow

- Apply schema changes through migrations only
- Keep inventory-changing logic wrapped in transactions
- Keep stock movement creation coupled with stock mutations
- Add tests for critical workflows (receiving, dispensing, transfer, refund)
- Move secrets to environment variables before deployment

## Known Refactor Opportunities

- Split the large views.py into per-feature modules
- Move inline forms from views to forms.py
- Add automated test suite for regression prevention
- Introduce service layer for inventory mutation workflows

## Academic Context

This project demonstrates Software Engineering 2 concepts in a practical inventory system:

- Requirements to implementation mapping
- Layered architecture with MVC-style Django patterns
- Data integrity and transactional consistency
- Role-based access and operational governance
- Maintainability concerns and refactor opportunities

## License and Use

This repository is for academic and educational use unless otherwise specified by the author.

## Data Flow Diagram (Text-Based)

The system follows a request-driven flow where data is validated, written to MySQL through Django ORM, and reflected back into operational dashboards.

```text
User (Manager/Staff)
	|
	| HTTP Request (form submit, modal AJAX, page load)
	v
Django URL Router (Pharmacy_Inventory/urls.py -> base/urls.py)
	|
	v
View Function/Class (base/views.py)
	|
	|-- Permission checks (role/user)
	|-- Form parsing and validation
	|-- Domain logic orchestration
	v
Model Layer (base/models.py)
	|
	|-- Create/Update business entities
	|   - Medicine, StockBatch, PurchaseOrder, Sale, Refund, etc.
	|
	|-- Create audit artifacts
	|   - StockMovement, ActivityLog, Notification
	v
MySQL Database (SoftEng2_InvementoryManagement)
	|
	v
Querysets returned to Views
	|
	v
Template Rendering (base/templates/...)
	|
	v
UI Response (tables, status badges, metrics, modals)
```

### Critical Inventory Mutation Flows

1. Purchase Order -> Received
- Endpoint updates PO status
- Remaining line quantities are converted into StockBatch rows
- StockMovement entries are created for stock-in traceability
- Inventory, Expiration, Transfer, and Batch pages immediately show new stock

2. Dispense/Sale
- FIFO deduction from available batches
- StockMovement reason=sale recorded per deduction
- Sale and SaleLineItem totals/discount/payment are finalized

3. Transfer
- FIFO deduction for requested transfer quantity
- StockMovement reason=transfer logged with destination details

4. Refund
- Refund record created and approval flow applied
- Returned quantities are restored to batch inventory
- StockMovement reason=returned recorded

## Feature-to-File Mapping (Endpoint Level)

The table below maps major endpoints to their main implementation files.

| Feature | Endpoint | Main View Handler | Key Model(s) | Main Template(s) |
|---|---|---|---|---|
| Dashboard | /dashboard/ | DashboardView | ActivityLog, Notification, StockBatch | base/templates/dashboard/dashboard.html |
| Medicines | /medicines/ | MedicineListView | Medicine, Category, ProductType | base/templates/medicine/medicine_list.html |
| Add Medicine | /medicines/add/ | MedicineCreateView | Medicine | base/templates/medicine/medicine_form.html |
| Batches | /batches/ | StockBatchListView | StockBatch | base/templates/medicine/batch_list.html |
| Receive Batches | /batches/receive/ | batch_receive_form | PurchaseOrder, PurchaseOrderLine, StockBatch, StockMovement | base/templates/medicine/batch_receive_form.html |
| Dispense | /dispense/ | DispenseView | Sale, SaleLineItem, StockBatch, StockMovement | base/templates/medicine/dispense_form.html |
| Movements | /movements/ | StockMovementListView | StockMovement | base/templates/medicine/movement_list.html |
| Invoice | /invoice/<sale_id>/ | view_invoice | Sale, SaleLineItem | base/templates/sales/invoice.html |
| Refund List | /refunds/ | RefundListView | Refund, Sale | base/templates/sales/refund_list.html |
| Refund Create | /refunds/new/ | RefundCreateView | Refund, StockMovement | base/templates/sales/refund_form.html |
| Sales Report | /report/ | SalesReportView | Sale, StockMovement | base/templates/sales/sales_report.html |
| Transfer | /transfer/ | TransferView | StockBatch, StockMovement | base/templates/transfer/transfer_form.html |
| Inventory | /actual-inventory/ | ActualInventoryView | StockBatch, Medicine | base/templates/medicine/actual_inventory.html |
| Expiration | /expiration-monitor/ | ExpirationMonitorView | StockBatch | base/templates/medicine/expiration_monitor.html |
| Ordering List | /orders/ | OrderingListView | Ordering, OrderedProduct | base/templates/ordering/order_list.html |
| Purchase Order List | /purchase-order/ | purchase_order_list | PurchaseOrder, PurchaseOrderLine, Supplier | base/templates/medicine/purchase_order_list.html |
| Purchase Order Add | /purchase-order/add/ | purchase_order_add | PurchaseOrder, PurchaseOrderLine, Supplier | base/templates/medicine/purchase_order_form.html |
| Purchase Order Status | /purchase-order/<pk>/update-status/ | purchase_order_update_status | PurchaseOrder, PurchaseOrderLine, StockBatch, StockMovement | base/templates/medicine/purchase_order_list.html |
| Notifications | /notifications/ | NotificationListView | Notification | base/templates/notifications/notification_list.html |

### Core Source Files for Developers

- base/views.py: Main application logic and workflow orchestration
- base/models.py: Domain models, stock math, and movement logging behavior
- base/forms.py: Reusable forms and validation logic
- base/urls.py: Endpoint registration for all feature modules
- base/context_processors.py: Global notification counters and shared context
- Pharmacy_Inventory/settings.py: Runtime, database, middleware, and template settings

## Troubleshooting Guide

This section captures common errors encountered during development and how to fix them.

### 1. MySQL Connection Refused

Error example:
- django.db.utils.OperationalError: (2002, "Can't connect to server on 'localhost' (10061)")

Cause:
- MySQL server is not running or wrong DB host/port credentials.

Fix:
1. Start MySQL service.
2. Confirm host, port, username, and password in Pharmacy_Inventory/settings.py.
3. Re-run:

```bash
python manage.py check
python manage.py migrate
```

### 2. Missing Table Error After Migration

Error example:
- ProgrammingError (1146): Table ... doesn't exist

Cause:
- Migration history does not match current model schema.

Fix workflow:
1. Verify migration files define the expected tables/fields.
2. If schema drift is severe and data reset is acceptable, recreate DB:

```sql
DROP DATABASE IF EXISTS SoftEng2_InvementoryManagement;
CREATE DATABASE SoftEng2_InvementoryManagement CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

3. Re-apply migrations:

```bash
python manage.py migrate
```

### 3. PO Marked Received But Stock Not Visible

Symptoms:
- PO status becomes Received, but no changes appear in:
  - Inventory page
  - Expiration monitor
  - Transfer module
  - Stock batch list

Cause:
- Status update happened without creating StockBatch and StockMovement records.

Fix:
- Ensure purchase_order_update_status performs auto stock-in when transitioning to Received.
- Verify each PO line updates quantity_received and creates corresponding batches.

Quick validation:

```bash
python manage.py shell -c "from base.models import StockBatch, PurchaseOrder; print('batches=', StockBatch.objects.count()); print('po=', PurchaseOrder.objects.count())"
```

### 4. Interactive makemigrations Prompt Blocks Automation

Symptom:
- Terminal gets stuck asking for one-off default (for new non-null fields).

Fix options:
1. Add default in model or migration definition explicitly.
2. Re-run makemigrations and provide a safe default.
3. Avoid running other commands in the same terminal while prompt is active.

### 5. Wrong Python Interpreter / Missing Django

Error example:
- ModuleNotFoundError: No module named 'django'

Cause:
- Command executed in a Python environment without required packages.

Fix:
1. Use the interpreter where Django is installed.
2. Install missing packages:

```bash
pip install django mysqlclient
```

3. Re-run command with the correct interpreter.

### 6. General Recovery Checklist

When things look inconsistent, run this sequence:

```bash
python manage.py check
python manage.py showmigrations
python manage.py migrate
python manage.py runserver
```

If errors persist, inspect:
- base/migrations/
- Pharmacy_Inventory/settings.py
- base/views.py inventory mutation endpoints
