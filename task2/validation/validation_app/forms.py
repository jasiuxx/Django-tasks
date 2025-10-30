
from django import forms
from . models import Pesel 

class PeselForm(forms.ModelForm):
    class Meta:
        model=Pesel
        fields="__all__"

    def clean_number(self):
        number=self.cleaned_data.get('number')
        number_list=list(number)
        if len(number_list)<11:
            raise forms.ValidationError("Za krótki numer")
        factors=[1,3,7,9,1,3,7,9,1,3]
        sum=0
        for i,factor in enumerate(factors):
            print('i ',number_list[i],' factor ',factor)
            sum+=factor*int(number_list[i])

        print(sum)

        second_number=sum%10
        test=(10-second_number)%10
        if test!=int(number_list[10]):
            raise forms.ValidationError("Błędny pesel")
        return number