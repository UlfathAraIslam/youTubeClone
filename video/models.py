from django.db import models

# Create your models here.
class Channel(models.Model):
    name = models.CharField(max_length=255)
    logo = models.URLField()
    is_channel_verified = models.BooleanField(default=False)
    subscribers_count = models.IntegerField(default=0)
    description = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
class VideoContent(models.Model):
    class VideoTypeChoices(models.TextChoices):
        GENERAL_VIDEO = "GENERAL_VIDEO", "General Video"
        SHORT_VIDEO = "SHORT_VIDEO", "Short Video"
    title = models.CharField(max_length=255)
    thumbnail = models.URLField()
    channel = models.ForeignKey(Channel,on_delete=models.CASCADE)
    views_count = models.IntegerField(default=0)
    uploaded_time = models.CharField(max_length=255)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    video_type = models.CharField(
        max_length=255,
        choices=VideoTypeChoices.choices,
        default=VideoTypeChoices.GENERAL_VIDEO
    )
    
    def __str__(self):
        return self.title