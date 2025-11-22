from django import forms
from django.contrib.auth.models import User
from app1.models import Cart,Order



class UserRegisterForm(forms.ModelForm):
    class Meta:
       model=User
       fields=["username","password","email"]
       widgets={
          "username":forms.TextInput(attrs={"class":"form-control","placeholder":"Enter the username"}),
          "password":forms.PasswordInput(attrs={"class":"form-control","placeholder":"Enter the password"}),
          "email":forms.EmailInput(attrs={"class":"form-control","placeholder":"Enter the email"})
      }
       

class UserLoginForm(forms.ModelForm):
    class Meta:
       model=User
       fields=["username","password"]
       widgets={
          "username":forms.TextInput(attrs={"class":"form-control","placeholder":"Enter the username"}),
          "password":forms.PasswordInput(attrs={"class":"form-control","placeholder":"Enter the password"}),
      }
       
class CartForm(forms.ModelForm):
    class Meta:
        model=Cart
        fields=['quantity']
        widgets={
            'quantity':forms.NumberInput(attrs={'class':'form-control'})
        }

class OrderForm(forms.ModelForm):
    class Meta:
        model=Order
        fields=['address']
        widgets={

            'address':forms.Textarea(attrs={'class':'form-control'})
        }