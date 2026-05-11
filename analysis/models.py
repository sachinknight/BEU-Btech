from django.db import models
from pyq.models import Subject

# Create your models here.

#Topic Analysis Model
class TopicAnalysis(models.Model):

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    topic_name = models.CharField(max_length=200)

    frequency = models.IntegerField(default=0)

    importance = models.CharField(
        max_length=20,
        choices=[
            ('High', 'High'),
            ('Medium', 'Medium'),
            ('Low', 'Low')
        ]
    )

    def __str__(self):
        return self.topic_name