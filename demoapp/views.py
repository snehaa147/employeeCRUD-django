from django.shortcuts import render
from demoapp.models import Employee
from demoapp.forms import EmployeeForm
from django.shortcuts import redirect

# Create your views here.
def retrieve_view(request):
    emp=Employee.objects.all()
    return render(request,'demoapp/index.html',{'emp':emp})

def create_view(request):
    form = EmployeeForm()
    if request.method=='POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('/home')
    return render(request,'demoapp/create.html',{'form':form})

def delete_view(request,id):
    emp=Employee.objects.get(id=id)
    emp.delete()
    return redirect('/home')

def update_view(request,id):
    emp=Employee.objects.get(id=id)
    if request.method=='POST':
        form = EmployeeForm(request.POST,instance=emp)
        if form.is_valid():
            form.save()
        return redirect('/home')
    return render(request,'demoapp/update.html',{'emp':emp})
