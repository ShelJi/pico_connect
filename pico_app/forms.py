from django import forms
from .models import RelayState


class RelayForm(forms.ModelForm):

    class Meta:
        model = RelayState
        fields = ["relay"]