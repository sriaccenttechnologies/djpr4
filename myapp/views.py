from django.shortcuts import render,redirect
from.models import student_details_model

#----------------------------------------------
def  show(request):
    data=student_details_model.objects.all()
    return render(request,'show.html',{'data':data})
#----------------------------------------------
def save(request):
    if request.method=="POST":
        regno=request.POST.get("regno") # <input type="text" name="regno" id="regno">1008 <br><br>
        name=request.POST.get("name")#<input type="text" name="name" id="name">sri <br><br>
        age=request.POST.get("age")#<input type="text" name="age" id="age">18 <br><br>

        obj=student_details_model()
        obj.regno=regno  #1008
        obj.name=name #srinithi
        obj.age=age #18
        obj.save()
        return redirect('show')
    return render(request,'save.html')
#----------------------------------------------
def  update(request,id):
     data=student_details_model.objects.get(id=id) #select * from student_model where id=34
     if request.method=="POST":
         data.regno=request.POST.get("regno")
         data.name=request.POST.get("name")
         data.age=request.POST.get("age")
         data.save()
         return redirect('show')
     return render(request,'update.html',{'data':data})


def delete(request,id):
    data=student_details_model.objects.get(id=id)
    data.delete()
    return redirect('show')

