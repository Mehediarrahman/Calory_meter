from django import forms
from .models import *

class ProfileForm(forms.ModelForm): 

    class Meta:      

        model = UserInfoModel
        fields = '__all__'
        exclude= ['user','bmr']
        
        
class ConsumedForm(forms.ModelForm): 

    class Meta:      

        model = ConsumedCaloryModel
        fields = '__all__'
        exclude= ['user']
        
        
        
