from django.db import models

from education.models import Module

# Create your models here.
class Task(models.Model):

    module = models.ForeignKey(Module,on_delete = models.CASCADE,related_name = "tasks")

    title = models.CharField(max_length = 150)

    description = models.TextField(null = True)

    files = models.FileField(upload_to = "tasks/",null = True,blank = True)

    created_at = models.DateTimeField(auto_now_add = True)

    updated_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):

        return self.title