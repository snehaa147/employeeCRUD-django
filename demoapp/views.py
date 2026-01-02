from django.shortcuts import render
from demoapp.models import Employee
from demoapp.forms import EmployeeForm
from django.shortcuts import redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import EmployeeSerializer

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

@api_view(['GET', 'POST'])
def employee_api(request):
    if request.method == 'GET':
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def employee_detail_api(request, id):
    try:
        employee = Employee.objects.get(id=id)
    except Employee.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = EmployeeSerializer(employee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
