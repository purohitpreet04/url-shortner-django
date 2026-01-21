from core.models import Tenant
from django.contrib.auth.models import User

def run():
    # create Superuser if not exists
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'password')
        print("Superuser 'admin' created with password 'password'")

    # Create Tenant 1 (localhost)
    t1, created1 = Tenant.objects.get_or_create(
        domain='localhost:8000',
        defaults={
            'name': 'Localhost Brand',
            'title': 'Red Reseller',
            'primary_color': '#e74c3c', # Red
            'secondary_color': '#c0392b'
        }
    )
    if created1:
        print(f"Created Tenant: {t1.name}")
    else:
        print(f"Tenant {t1.name} already exists")

    # Create Tenant 2 (127.0.0.1)
    t2, created2 = Tenant.objects.get_or_create(
        domain='127.0.0.1:8000',
        defaults={
            'name': 'IP Brand',
            'title': 'Blue Reseller',
            'primary_color': '#3498db', # Blue
            'secondary_color': '#2980b9'
        }
    )
    if created2:
        print(f"Created Tenant: {t2.name}")
    else:
        print(f"Tenant {t2.name} already exists")

if __name__ == '__main__':
    run()
