from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return f'{self.user.username}'
    
class Home(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='home')  
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=2)
    zip_code = models.CharField(max_length=5)

    def __str__(self):
        return f'{self.address}, {self.city}, {self.state} {self.zip_code}'

class Outage(models.Model):
    home = models.OneToOneField(Home, on_delete=models.CASCADE, related_name='outage')
    latitude = models.FloatField()
    longitude = models.FloatField()    
    status = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.status} - {self.latitude}, {self.longitude}'
    
class Obstacle(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='obstacle')
    latitude = models.FloatField()
    longitude = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.created_at} - {self.latitude}, {self.longitude}"

class Flood(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='flood')
    latitude = models.FloatField()
    longitude = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.created_at} - {self.latitude}, {self.longitude}"

class MarkerVote(models.Model):
    MARKER_TYPES = (
        ('outage', 'Outage'),
        ('obstacle', 'Obstacle'),
        ('flood', 'Flood'),
    )
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    marker_id = models.IntegerField()
    marker_type = models.CharField(max_length=10, choices=MARKER_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)
    is_upvote = models.BooleanField()

    class Meta:
        unique_together = ('user', 'marker_id', 'marker_type')
