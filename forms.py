from django import forms
from django.contrib.auth.models import User
from .models import Mensaje


class MensajeForm(forms.ModelForm):
    destinatario = forms.ModelChoiceField(
        queryset=User.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Para'
    )

    class Meta:
        model = Mensaje
        fields = ['destinatario', 'asunto', 'cuerpo']
        widgets = {
            'asunto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Asunto del mensaje'}),
            'cuerpo': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'Escribí tu mensaje...'}),
        }
        labels = {
            'asunto': 'Asunto',
            'cuerpo': 'Mensaje',
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            self.fields['destinatario'].queryset = User.objects.exclude(pk=user.pk)
