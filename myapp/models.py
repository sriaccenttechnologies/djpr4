from django.db import models

class student_details_model(models.Model):
    regno=models.IntegerField()
    name=models.CharField(max_length=20)
    age=models.IntegerField()

    def __str__(self):
        return self.name
