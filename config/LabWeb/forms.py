from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Cliente, Empleado, Area, Examen

#----------Formularios visibles para Usuarios----------#

class ClienteRegistroForm(UserCreationForm):
    password1 = forms.CharField(
        label="Contraseña:",
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    password2 = forms.CharField(
        label="Confirmar contraseña:",
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Cliente
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'rut',
            'telefono',
            'direccion',
        ]
        labels = {
            'username': 'Nombre de usuario:',
            'first_name': 'Nombre:',
            'last_name': 'Apellido:',
            'email': 'Correo electrónico:',
            'rut': 'Rut:',
            'telefono': 'Teléfono:',
            'direccion': 'Dirección:',
        }
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'rut': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    def clean_rut(self):
        rut = self.cleaned_data['rut']
        rut= rut.replace(".", "").replace("-", "")
        digito_verificador = rut[-1].upper()
        DIGITOS_VALIDOS = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "K")

        if not rut:
            raise forms.ValidationError("El Rut es requerido.")
        
        if len(rut) < 8:
            raise forms.ValidationError(
                "El Rut no es válido."
            )
        
        if digito_verificador not in DIGITOS_VALIDOS:
            raise forms.ValidationError(
                "El Rut no es válido."
            )
        
        return rut

class ClienteActualizarForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'rut',
            'telefono',
            'direccion',
        ]
        labels = {
            'username': 'Nombre de usuario:',
            'first_name': 'Nombre:',
            'last_name': 'Apellido:',
            'email': 'Correo electrónico',
            'rut': 'Rut:',
            'telefono': 'Teléfono:',
            'direccion': 'Dirección:',
        }
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'rut': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].disabled = True
        self.fields['rut'].disabled = True    
       

#----------Formularios visibles para Administradores----------#

class EmpleadoRegistroForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = [
            "rut",
            "nombre",
            "apellido",
            "cargo",
            "area",
            "telefono",
            "email",
            "foto",
        ]
        labels = {
            "rut": "Rut:",
            "nombre": "Nombre:",
            "apellido": "Apellido:",
            "cargo": "Cargo:",
            "area": "Área:",
            "telefono": "Teléfono:",
            "email": "Correo electrónico:",
            "foto": "Foto de perfil:",
        }
        widgets = {
            "rut": forms.TextInput(attrs={"class": "form-control"}),
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "apellido": forms.TextInput(attrs={"class": "form-control"}),
            "cargo": forms.TextInput(attrs={"class": "form-control"}),
            "area": forms.Select(attrs={"class": "form-control"}),
            "telefono": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "foto": forms.FileInput(attrs={"class": "form-control"}),
        }
    
    def clean_rut(self):
        rut = self.cleaned_data['rut']
        rut= rut.replace(".", "").replace("-", "")
        digito_verificador = rut[-1].upper()
        DIGITOS_VALIDOS = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "K")

        if not rut:
            raise forms.ValidationError("El Rut es requerido.")
        
        if len(rut) < 8:
            raise forms.ValidationError(
                "El Rut no es válido."
            )
        
        if digito_verificador not in DIGITOS_VALIDOS:
            raise forms.ValidationError(
                "El Rut no es válido."
            )
        
        return rut





class AreaForm(forms.ModelForm):
    class Meta:
        model = Area
        fields = "__all__"
        labels = {
            "nombre": "Nombre:",
            "descripcion": "Descripción:",
            "imagen": "Imagen:",
        }
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "descripcion": forms.Textarea(attrs={"class": "form-control"}),
            "imagen": forms.FileInput(attrs={"class": "form-control"}),
        }


class ExamenForm(forms.ModelForm):
    class Meta:
        model = Examen
        fields = "__all__"

        labels = {
            "nombre": "Nombre:",
            "descripcion": "Descripción:",
            "area": "Área:",
            "precio": "Precio:",
        }

        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "descripcion": forms.Textarea(attrs={"class": "form-control"}),
            "area": forms.Select(attrs={"class": "form-control"}),
            "precio": forms.NumberInput(attrs={"class": "form-control"}),
        } 


