from django import forms
from .models import CustomUser as User

class UserCreationForm(forms.ModelForm):
    p1=forms.CharField(label='Password',widget=forms.PasswordInput)
    p2=forms.CharField(label='Password',widget=forms.PasswordInput)

    class Meta:
        model=User
        fields=['full_name','username','email']
    def clean_p2(self):
        p1=self.cleaned_data.get('p1')
        p2=self.cleaned_data.get('p2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords do not match")
        return p2
    def save(self,commit=True):
        user=super().save(commit=False)
        user.set_password(self.cleaned_data['p1'])
        if commit:
            user.save()
        return user
class UserLoginForm(forms.Form):
    username=forms.CharField()
    password=forms.CharField(widget=forms.PasswordInput)
