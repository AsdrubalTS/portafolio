from django import forms


class ContactoForm(forms.Form):
    nombre = forms.CharField(label="Tu nombre", max_length=100)
    email = forms.EmailField(label="Tu correo")
    asunto = forms.CharField(label="Asunto", max_length=150)
    mensaje = forms.CharField(label="Mensaje", max_length=3000, widget=forms.Textarea)
