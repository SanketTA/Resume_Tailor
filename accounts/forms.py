from django import forms
from django.contrib.auth import get_user_model
User = get_user_model()

class SignupForm(forms.Form):
    username = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True)
    confirm_password = forms.CharField(widget=forms.PasswordInput, required=True)

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True)  

class ProfileForm(forms.ModelForm):

    class Meta:

        model = User

        fields = [
            "first_name",
            "last_name",
            "email",
            "github",
            "linkedin",
            "career_knowledge",
        ]

        widgets = {

            "career_knowledge": forms.Textarea(
                attrs={
                    "rows": 30,
                    "placeholder": """Paste your complete professional background here.

                    Example:

                    Experience:
                    Worked at TCS...

                    Projects:
                    Resume Tailor
                    Food Recipe Generator

                    Skills:
                    Python
                    Django
                    React
                    AWS
                    SQL

                    Certifications:
                    AWS Cloud Practitioner

                    Achievements:
                    Hackathon Winner"""
                                    }
                                )
                            }

