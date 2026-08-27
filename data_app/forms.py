from django import forms


class DataEntryForm(forms.Form):
    content = forms.CharField(
        max_length=255,
        label="Enter Data"
    )