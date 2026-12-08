from django.db import models

class student_details_model(models.Model):
    regno=models.IntegerField()
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    paper1=models.IntegerField(null=True,blank=True)

    def __str__(self):
        return self.name

class student_table(models.Model):
    regno=models.IntegerField()
    name = models.CharField(max_length=50)
    gender = models.CharField(max_length=10)
    age = models.IntegerField()
    department = models.CharField(max_length=20)
    year= models.IntegerField()
    place= models.CharField(max_length=20)
    paper1= models.CharField(max_length=20)
    paper2= models.CharField(max_length=20)

    def __str__(self):
        return self.name


    
