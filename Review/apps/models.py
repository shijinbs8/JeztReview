from django.db import models

class Design(models.Model):
    title = models.CharField(max_length=255)
    image_1 = models.ImageField(upload_to='designs/')
    image_2 = models.ImageField(upload_to='designs/')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    link = models.URLField(blank=True)

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return self.title


class DesignLike(models.Model):
    design = models.ForeignKey(
        Design,
        related_name='likes',
        on_delete=models.CASCADE
    )
    ip_address = models.GenericIPAddressField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('design', 'ip_address')


class DesignFeedback(models.Model):
    design = models.ForeignKey(
        Design,
        related_name='feedbacks',
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=100, blank=True)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
