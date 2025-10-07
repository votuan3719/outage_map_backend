from django import forms
from django.contrib.auth.models import User
from .models import Profile, Home, Outage, Obstacle, Flood
from django.contrib.auth.password_validation import validate_password

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['phone_number']

class HomeForm(forms.ModelForm):
    class Meta:
        model = Home
        fields = ['address', 'city', 'state', 'zip_code']

class OutageForm(forms.ModelForm):
    class Meta:
        model = Outage
        fields = ['latitude', 'longitude', 'status']

class ObstacleForm(forms.ModelForm):
    class Meta:
        model = Obstacle
        fields = ['latitude', 'longitude']
        
class FloodForm(forms.ModelForm):
    class Meta:
        model = Flood
        fields = ['latitude', 'longitude']
