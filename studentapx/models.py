from django.db import models

class StudentRecord(models.Model):
    student_id = models.CharField(max_length=15, primary_key=True)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    year_level = models.IntegerField()
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name
