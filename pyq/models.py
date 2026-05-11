from django.db import models

class Branch(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Semester(models.Model):
    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE
    )

    number = models.IntegerField()

    def __str__(self):
        return f"{self.branch.name} - Semester {self.number}"


class Subject(models.Model):
    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class PYQ(models.Model):
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    year = models.IntegerField()

    pdf = models.FileField(upload_to='pyqs/')

    def __str__(self):
        return f"{self.subject.name} - {self.year}"