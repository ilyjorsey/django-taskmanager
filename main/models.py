from django.db import models

class Tasks(models.Model):
    name_task = models.CharField(max_length=100)
