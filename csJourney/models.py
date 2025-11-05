from django.db import models # type: ignore

class LearningEntry(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField(null=True, blank=True)
    description = models.TextField()

    def __str__(self):
        return self.title
