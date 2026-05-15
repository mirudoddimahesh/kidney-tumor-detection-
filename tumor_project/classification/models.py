from django.db import models


class Algorithm(models.Model):
    """
    Stores details about algorithms used in the project.
    This helps in documenting and extending the system.
    """

    MODULE_CHOICES = [
        ('Enhancement', 'Image Enhancement'),
        ('Feature Extraction', 'Feature Extraction'),
        ('Fusion', 'Feature Fusion'),
        ('Classification', 'Classification'),
    ]

    name = models.CharField(max_length=100)
    algorithm_type = models.CharField(max_length=100)
    module = models.CharField(
        max_length=50,
        choices=MODULE_CHOICES
    )
    description = models.TextField()
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
