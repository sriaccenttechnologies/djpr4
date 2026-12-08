from django.shortcuts import render,redirect
from.models import student_details_model
from.models import student_table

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
        paper1=request.POST.get("paper1")

        obj=student_details_model()
        obj.regno=regno 
        obj.name=name 
        obj.age=age 
        obj.paper1=paper1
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
         data.paper1=request.POST.get("paper1")
         print(request.POST.get("paper1"))
         data.save()
         return redirect('show')
     return render(request,'update.html',{'data':data})

#----------------------------------------------
def delete(request,id):
    data=student_details_model.objects.get(id=id)
    data.delete()
    return redirect('show')
#----------------------------------------------
def child_template(request):
    return render(request,'child_template.html')


def orm_output(request):
     data=student_table.objects.all()
     data=student_table.objects.get(id=15)
     data=student_table.objects.filter(age=25)
     data=student_table.objects.filter(age__gt=25)
     data=student_table.objects.filter(age__lt=25)
     data=student_table.objects.filter(age__gte=25)
     data=student_table.objects.filter(age__lte=25)
     data=student_table.objects.exclude(age=25)
     
     #print(data.regno,data.name,data.age)

     for d in data:
         print(d.regno,d.name,d.age)

     return render(request,'orm_output.html')




