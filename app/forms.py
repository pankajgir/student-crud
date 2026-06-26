from django import forms
from .models import Student

class studentform(forms.ModelForm):
    class Meta:
        model=Student
        fields=['name','age','email']

    def clean_age(self):
        age=self.cleaned_data.get('age')
        if age<18:
            raise forms.ValidationError('form must be age 18 above')
        return age
