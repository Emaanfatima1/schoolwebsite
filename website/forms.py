from django import forms


class AdmissionForm(forms.Form):
    GENDER_CHOICES = [('','-- Select Gender --'),('Male','Male'),('Female','Female'),('Other','Other')]
    COURSE_CHOICES = [('','-- Select Grade --'),('Grade 6','Grade 6'),('Grade 7','Grade 7'),('Grade 8','Grade 8'),('Grade 9','Grade 9'),('Grade 10','Grade 10')]
    full_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'placeholder':'Full Name'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder':'Email Address'}))
    phone = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'placeholder':'Phone Number'}))
    gender = forms.ChoiceField(choices=GENDER_CHOICES)
    course = forms.ChoiceField(choices=COURSE_CHOICES)
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}), required=False)
    message = forms.CharField(widget=forms.Textarea(attrs={'placeholder':'Any message...','rows':4}), required=False)


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'placeholder':'Your Full Name'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder':'Your Email'}))
    subject = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'placeholder':'Subject'}))
    message = forms.CharField(widget=forms.Textarea(attrs={'placeholder':'Your message...','rows':5}))


class LoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={'placeholder':'Username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'Password'}))