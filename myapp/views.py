from django.shortcuts import render,redirect
from.models import student_details_model

#----------------------------------------------
def  show(request):
    data=student_details_model.objects.all()
    return render(request,'show.html',{'data':data})
#----------------------------------------------
def save(request):
    data=student_details_model.objects.all()
    if request.method=="POST":
        regno=request.POST.get("regno")
        name=request.POST.get("name")
        age=request.POST.get("age")

        obj=student_details_model()
        obj.regno=regno
        obj.name=name
        obj.age=age
        obj.save()
        return redirect('show')
    return render(request,'save.html')
#----------------------------------------------
def  update(request,id):
     data=student_details_model.objects.get(id=2)
     #select * from student where id=2
     return render(request,'update.html',{'data':data})
