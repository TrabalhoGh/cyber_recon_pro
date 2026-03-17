from flask import Flask, render_template_string
import socket

app = Flask(__name__)

template = """
<h1>CyberRecon Dashboard</h1>

<form method="post">
Target Domain: <input name="domain">
<input type="submit">
</form>

<pre>{{result}}</pre>
"""

@app.route("/", methods=["GET","POST"])
def home():

    result=""

    from flask import request

    if request.method == "POST":

        domain=request.form["domain"]

        ip=socket.gethostbyname(domain)

        result=f"Target IP: {ip}"

    return render_template_string(template,result=result)

app.run()