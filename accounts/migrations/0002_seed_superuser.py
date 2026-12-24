from django.contrib.auth.hashers import make_password
from django.db import migrations


def create_superuser(apps, schema_editor):
    User = apps.get_model('accounts', 'User')
    user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@cravely.local',
            'role': 'admin',
            'is_staff': True,
            'is_superuser': True,
        },
    )
    user.email = 'admin@cravely.local'
    user.role = 'admin'
    user.is_staff = True
    user.is_superuser = True
    user.password = make_password('Admin123')
    user.save()


def remove_superuser(apps, schema_editor):
    User = apps.get_model('accounts', 'User')
    User.objects.filter(username='admin', is_superuser=True).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('accounts', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_superuser, remove_superuser),
    ]
