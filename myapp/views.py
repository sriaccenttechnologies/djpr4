from django.shortcuts import render
from.models import student_details_model

def  show(request):
    data=student_details_model.objects.all()
    return render(request,'show.html',{'data':data})
