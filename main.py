from flask import *
from public import public
from phc import phc
from ashaworker import ashaworker
from doctor import doctor
from admin import admin

app=Flask(__name__)
app.secret_key='abcd'
app.register_blueprint(public)
app.register_blueprint(phc,url_prefix="/phc")
app.register_blueprint(ashaworker,url_prefix="/ashaworker")
app.register_blueprint(doctor,url_prefix="/doctor")
app.register_blueprint(admin,url_prefix="/admin")
app.run(debug=True)