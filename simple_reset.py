import random
import string
from flask import Flask, render_template_string, request

app = Flask(__name__)

def generate_password():
    pass_len = 4
    charValue = string.ascii_uppercase + string.ascii_lowercase + string.digits
    password = ""
    for i in range(pass_len):
        password += random.choice(charValue)
    pass_len = 2
    charpun = string.punctuation
    passme = ""
    for i in range(pass_len):
        passme += random.choice(charpun)
    password += passme
    return password

HTML = '''
<!DOCTYPE html>
<html>
<head><title>Password Reset</title></head>
<body>
<h1>Reset Your Password</h1>
<form method="post">
<button type="submit">Generate New Password</button>
</form>
{% if password %}
<p><strong> New password suggested to You: {{ password }}</strong></p>
{% endif %}
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    password = None
    if request.method == 'POST':
        password = generate_password()
    return render_template_string(HTML, password=password)

if __name__ == '__main__':
    app.run(debug=True)