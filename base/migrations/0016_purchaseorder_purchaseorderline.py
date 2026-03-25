from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    dependencies = [
        ('base', '0013_remove_unused_discount_types'),
    ]

    operations = [
        # Add manufactured_date to StockBatch
        migrations.AddField(
            model_name='stockbatch',
            name='manufactured_date',
            field=models.DateField(blank=True, null=True, help_text='Manufacturing date of the medicine'),
        ),
        # Create Supplier model
        migrations.CreateModel(
            name='Supplier',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('is_deleted', models.BooleanField(default=False)),
                ('name', models.CharField(max_length=200)),
                ('contact_person', models.CharField(blank=True, max_length=200, null=True)),
                ('phone', models.CharField(blank=True, max_length=50, null=True)),
                ('email', models.CharField(blank=True, max_length=200, null=True)),
                ('address', models.TextField(blank=True, null=True)),
                ('status', models.CharField(choices=[('Active', 'Active'), ('Inactive', 'Inactive')], default='Active', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'ordering': ['name'],
            },
        ),
        # Create PurchaseOrder model
        migrations.CreateModel(
            name='PurchaseOrder',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('is_deleted', models.BooleanField(default=False)),
                ('po_date', models.DateField(default=django.utils.timezone.now)),
                ('expected_delivery_date', models.DateField(blank=True, null=True)),
                ('status', models.CharField(choices=[('Draft', 'Draft'), ('Ordered', 'Ordered'), ('In Delivery', 'In Delivery'), ('Received', 'Received'), ('Cancelled', 'Cancelled')], default='Draft', max_length=20)),
                ('notes', models.TextField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('created_by', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='created_purchase_orders', to='auth.user')),
                ('supplier', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='purchase_orders', to='base.supplier')),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
        # Create PurchaseOrderLine model
        migrations.CreateModel(
            name='PurchaseOrderLine',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('quantity_ordered', models.PositiveIntegerField(help_text='Quantity ordered')),
                ('quantity_received', models.PositiveIntegerField(default=0, help_text='Quantity received into stock')),
                ('unit', models.CharField(default='box', help_text='Unit type: box, pack, piece', max_length=50)),
                ('unit_cost', models.DecimalField(decimal_places=2, help_text='Cost per unit', max_digits=12)),
                ('manufactured_date', models.DateField(blank=True, help_text='Manufacturing date of the medicine', null=True)),
                ('expiration_date', models.DateField(blank=True, help_text='Expiration date of the medicine', null=True)),
                ('remarks', models.TextField(blank=True, null=True)),
                ('medicine', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='purchase_order_lines', to='base.medicine')),
                ('purchase_order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lines', to='base.purchaseorder')),
            ],
        ),
    ]
