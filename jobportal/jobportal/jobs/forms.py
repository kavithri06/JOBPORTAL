from django import forms
from .models import Job, Application


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'company', 'location', 'job_type', 'description', 'requirements', 'salary']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Job Title'}),
            'company': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Company Name'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location'}),
            'job_type': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Job Description'}),
            'requirements': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Job Requirements'}),
            'salary': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 50000 per year'}),
        }


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['resume', 'cover_letter']
        widgets = {
            'cover_letter': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Write a short cover letter...'}),
            'resume': forms.FileInput(attrs={'class': 'form-control'}),
        }


# Search form - just simple fields, no model attached
class JobSearchForm(forms.Form):
    keyword = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Job title or keyword'})
    )
    location = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location'})
    )
    job_type = forms.ChoiceField(
        required=False,
        choices=[('', 'All Types'), ('full_time', 'Full Time'), ('part_time', 'Part Time'),
                 ('internship', 'Internship'), ('freelance', 'Freelance')],
        widget=forms.Select(attrs={'class': 'form-control'})
    )
