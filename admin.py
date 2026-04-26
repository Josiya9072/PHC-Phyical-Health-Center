from flask import *
from database import *

admin=Blueprint('admin',__name__)

@admin.route('/adminhome')
def adminhome():
	return render_template('adminhome.html')

@admin.route('/admin_view_phc', methods=['post','get'])
def admin_view_phc():
	data={}
	if 'action' in request.args:
		action=request.args['action']
		login_id=request.args['login_id']
	else:
		action=None
	if action=='update':
		q="update login set user_type='phc' where login_id='%s'"%(login_id)
		update(q)
		return redirect(url_for('admin.admin_view_phc'))
	if action=='delete':
		q="delete from login where login_id='%s'"%(login_id)
		delete(q)
		qd="delete from phc where login_id='%s'"%(login_id)
		delete(qd)
		return redirect(url_for('admin.admin_view_phc'))
	q="select * from phc inner join login using(login_id)"
	data['view']=select(q)
	return render_template('admin_view_phc.html',data=data)
@admin.route('admin_view_ashaworker')
def admin_view_ashaworker():
	data={}
	q="select * from ashaworker inner join phc using(phc_id)"
	data['view']=select(q)
	return render_template('admin_view_ashaworker.html',data=data)
@admin.route('admin_view_pregnantladies')
def admin_view_pregnantladies():
	data={}
	q="select *,ashaworker.fname as asha_name from pregnant_ladies inner join health using(health_id) inner join ashaworker on ashaworker.login_id=pregnant_ladies.login_id"
	data['view']=select(q)
	return render_template('admin_view_pregnantladies.html',data=data)
@admin.route('admin_view_doctor')
def admin_view_doctor():
	data={}
	q="select * from health inner join phc using(phc_id)"
	data['view']=select(q)
	return render_template('admin_view_doctor.html',data=data)
@admin.route('admin_logout')
def admin_logout():
	return redirect(url_for('public.home'))