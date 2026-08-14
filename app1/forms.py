from django import forms
from .models import jadmin
class jadminform(forms.ModelForm):
    def __init__(self, *args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['name'].widget.attrs['placeholder']='Please Enter Name'
        self.fields['name'].widget.attrs['class']='form-control'
        self.fields['email'].widget.attrs['placeholder']='Please Enter Email'
        self.fields['email'].widget.attrs['class']='form-control'
        self.fields['phno'].widget.attrs['placeholder']='Please Enter Phone Number'
        self.fields['phno'].widget.attrs['class']='form-control'
        self.fields['pas'].widget.attrs['placeholder']='Please Enter Password'
        self.fields['pas'].widget.attrs['class']='form-control'
        self.fields['rpas'].widget.attrs['placeholder']='Please Enter Re Password'
        self.fields['rpas'].widget.attrs['class']='form-control'
    pas=forms.CharField(widget=forms.PasswordInput)
    rpas=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model=jadmin
        fields='__all__'