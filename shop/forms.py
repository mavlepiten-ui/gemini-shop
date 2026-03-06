from django import forms


class RecommendationForm(forms.Form):
    query = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'What are you looking for?',
            'aria-label': 'Search query'
        })
    )
    top_n = forms.IntegerField(
        min_value=1,
        max_value=20,
        initial=5,
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Number of recommendations'
        })
    )
