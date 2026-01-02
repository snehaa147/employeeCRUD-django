import os
import django

# Set the settings module for the project
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CRUDProject.settings')

# Initialize Django
django.setup()

from demoapp.models import Employee
from faker import Faker

fobj = Faker()

def populate(n):
    for _ in range(n):
        feno = fobj.random_int(min=101, max=999)
        fename = fobj.name()
        fesal = fobj.random_int(min=101, max=999)
        feaddress = fobj.city()
        Employee.objects.get_or_create(eno=feno, ename=fename, esal=fesal, eaddress=feaddress)

populate(70)
print("Database populated successfully!")
