from django import forms
from django.core.validators import MinLengthValidator
from django.forms import BaseInlineFormSet, inlineformset_factory

from .models import Ingredient, Recipe


class RecipeForm(forms.ModelForm):
    name = forms.CharField(
        min_length=3,
        max_length=60,
        validators=[MinLengthValidator(3)],
        widget=forms.TextInput(attrs={
            'minlength': 3,
            'maxlength': 60,
            'placeholder': 'e.g. Roasted tomato pasta',
        }),
    )
    description = forms.CharField(
        min_length=20,
        validators=[MinLengthValidator(20)],
        widget=forms.Textarea(attrs={
            'rows': 7,
            'minlength': 20,
            'placeholder': 'Describe the dish and write the preparation steps.',
        }),
    )

    class Meta:
        model = Recipe
        fields = ('name', 'course', 'description')
        widgets = {
            'course': forms.Select(attrs={'required': True}),
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        qs = Recipe.objects.filter(name__iexact=name)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError('A recipe with this name already exists.')
        return name


class IngredientForm(forms.ModelForm):
    name = forms.CharField(
        min_length=2,
        max_length=40,
        validators=[MinLengthValidator(2)],
        widget=forms.TextInput(attrs={
            'required': True,
            'minlength': 2,
            'maxlength': 40,
        }),
    )
    quantity = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'required': True,
            'maxlength': 100,
        }),
    )

    class Meta:
        model = Ingredient
        fields = ('name', 'quantity')


class IngredientBaseFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()
        names = set()
        for form in self.forms:
            if not hasattr(form, 'cleaned_data') or form.cleaned_data.get('DELETE'):
                continue
            name = form.cleaned_data.get('name')
            if not name:
                continue
            normalized = name.strip().lower()
            if normalized in names:
                raise forms.ValidationError('Each ingredient can only be listed once.')
            names.add(normalized)


IngredientFormSet = inlineformset_factory(
    Recipe,
    Ingredient,
    form=IngredientForm,
    formset=IngredientBaseFormSet,
    extra=0,
    can_delete=True,
    min_num=1,
    validate_min=True,
)


class RecipeSearchForm(forms.Form):
    name = forms.CharField(required=False, widget=forms.SearchInput(attrs={
        'placeholder': 'Recipe name',
    }))
    ingredient = forms.CharField(required=False, widget=forms.SearchInput(attrs={
        'placeholder': 'Ingredient',
    }))
    course = forms.ChoiceField(
        required=False,
        choices=[('', 'All courses'), *Recipe.Course.choices],
    )


class HomeSearchForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.SearchInput(attrs={
        'placeholder': 'Search recipes or ingredients',
    }))
    course = forms.ChoiceField(
        required=False,
        choices=[('', 'All courses'), *Recipe.Course.choices],
    )


class AdminSearchForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.SearchInput(attrs={
        'placeholder': 'Search recipe name or course',
    }))
