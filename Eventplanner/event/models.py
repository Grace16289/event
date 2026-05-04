from django.db import models
 
class EventVideo(models.Model):
    event_name=models.CharField(max_length=125,unique=True,default=None)
    views=models.IntegerField(default=0)
    event_date=models.DateTimeField(auto_now_add=True)
    description=models.TextField(default=None)
    video=models.FileField(upload_to='event_videos/')
    likes=models.IntegerField(default=0)
     

    def __str__(self):
        return self.event_name
