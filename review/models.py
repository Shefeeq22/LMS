from django.db import models
from django.conf import settings

from education.models import Course

# Create your models here.
class Review(models.Model):

    student = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete = models.CASCADE,related_name = "reviews")

    course = models.ForeignKey(Course,on_delete = models.CASCADE,related_name = "reviews")

    rating = models.FloatField()

    feedback = models.TextField(null = True)

    created_at = models.DateTimeField(auto_now_add = True)

    updated_at = models.DateTimeField(auto_now_add = True)

    class Meta:

        constraints = [

            models.UniqueConstraint(
                fields = ["student","course"],
                name = "unique_student_course_review"
            )
        ]

    def __str__(self):
        
        return f"{self.student} - {self.course} - {self.rating}"