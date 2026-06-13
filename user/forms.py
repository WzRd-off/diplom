from .models import UserNeiron, UserImage
from django import forms
from django.core.exceptions import ValidationError


class ImageForm(forms.ModelForm):
    class Meta:
        model = UserImage
        fields = ['razpoz_img']


class NeironForm(forms.ModelForm):
    class Meta:
        model = UserNeiron
        fields = ['neiron_file']


class GiperParametrs(forms.Form):
    layers = forms.IntegerField(min_value=1,max_value=5,
                               label="Кількість шарів",
                               required=True)
    # neirons = forms.IntegerField(min_value=400,max_value=2000,
    #                                label="Кол-во нейронов",
    #                                required=True)
    epochs = forms.IntegerField(min_value=1,max_value=1000,
                                   label="Кількість епох",
                                   required=True)
    mini_choise = forms.IntegerField(min_value=1,max_value=1000,
                                   label="Розмір міні-вибірки",
                                   required=True)

