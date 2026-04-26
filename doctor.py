from flask import *
from database import *
import uuid

doctor=Blueprint('doctor',__name__)
@doctor.route('doctor_home')
def doctor_home():
	return render_template('doctor_home.html')
@doctor.route('/doctor_pregnant_ladies_details')
def doctor_pregnant_ladies_details():
	data={}
	q="select * from pregnant_ladies inner join health using(health_id) where status='forword' and health_id='%s'"%(session['health_id'])
	data['view']=select(q)
	return render_template('doctor_pregnant_ladies_details.html',data=data)

@doctor.route('/doctor_view_medical_history')
def doctor_view_medical_history():
	data={}
	if 'user_id' in request.args:
		user_id=request.args['user_id']
	if 'action' in request.args:
		action=request.args['action']
		user_id=request.args['user_id']
		age=request.args['age']
	else:
		action=None
	if action=='check':
		if age>='18' and age<='29':
			qu="update medical_details set age_status='normal' where user_id='%s'"%(user_id)
			update(qu)
		elif age>'30' and age<='39':
			qu="update medical_details set age_status='mild' where user_id='%s'"%(user_id)
			update(qu)
		else:
			qu="update medical_details set age_status='risk' where user_id='%s'"%(user_id)
			update(qu)
	q="select * from medical_details inner join risk_assessment using(user_id) inner join pregnant_ladies using(user_id) where user_id='%s'"%(user_id)
	data['view']=select(q)
	return render_template('doctor_view_medical_history.html',data=data)


@doctor.route('/doctor_view_risk_assessment')
def doctor_view_risk_assessment():
	if 'user_id' in request.args:
		user_id=request.args['user_id']
	data={}
	q="select * from risk_assessment where user_id='%s'"%(user_id)
	data['view']=select(q)

	return render_template('doctor_view_risk_assessment.html',data=data)
@doctor.route('/doctor_manage_food',methods=['get','post'])
def doctor_manage_food():
	data={}
	if 'user_id' in request.args:
		user_id=request.args['user_id']
	if 'f_add' in request.form:
		food=request.form['food']
		food_details=request.form['food_details']
		f_image=request.files['f_image']	
		path="static/images"+str(uuid.uuid4())+f_image.filename
		f_image.save(path)
		q="insert into foodedetails values(null,'%s','%s','%s','%s')"%(food,food_details,user_id,path)
		insert(q)
		flash("Insert successfully")
		return redirect(url_for('doctor.doctor_pregnant_ladies_details'))
	if 'action' in request.args:
		action=request.args['action']
		user_id=request.args['user_id']
	else:
		action=None
	if action=='update':
		q="select * from foodedetails where user_id='%s'"%(user_id)
		data['up']=select(q)
	if action=='delete':
		q="delete from foodedetails where user_id='%s'"%(user_id)
		delete(q)
		flash("Delete successfully")
		return redirect(url_for('doctor.doctor_pregnant_ladies_details'))

	if 'update' in request.form:
		food=request.form['food']
		food_details=request.form['food_details']
		f_image=request.files['f_image']
		path="static/images"+str(uuid.uuid4())+f_image.filename
		f_image.save(path)
		q="update foodedetails set food='%s',details='%s',image='%s' where user_id='%s'"%(food,food_details,path,user_id)
		update(q)
		flash("Update successfully")
		return redirect(url_for('doctor.doctor_pregnant_ladies_details'))

	q="select * from foodedetails where user_id='%s'"%(user_id)
	data['view']=select(q)
	return render_template('doctor_manage_food.html',data=data)
@doctor.route('/doctor_view_vaccination')
def doctor_view_vaccination():
	data={}
	if 'user_id' in request.args:
		user_id=request.args['user_id']
	q="select * from vaccination where user_id='%s'"%(user_id)
	data['view']=select(q)
	return render_template('doctor_view_vaccination.html',data=data)
@doctor.route('/doctor_view_emergency_contact')
def doctor_view_emergency_contact():
	data={}
	if 'user_id' in request.args:
		user_id=request.args['user_id']
	q="select * from emergency_contact where user_id='%s'"%(user_id)
	data['view']=select(q)
	return render_template('doctor_view_emergency_contact.html',data=data)
@doctor.route('/doctor_send_complaint',methods=['get','post'])
def doctor_send_complaint():
	data={}
	if 'com_sub' in request.form:
		complaint=request.form['complaint']
		
		q="insert into complaint values(null,'%s','%s','pending',now(),'doctor')"%(session['login_id'],complaint)
		insert(q)
		flash("Send successfully")
		return redirect(url_for('doctor.doctor_home'))

	q="select * from complaint where login_id='%s'"%(session['login_id'])
	data['view']=select(q)
	
	return render_template('doctor_send_complaint.html',data=data)
@doctor.route('/doctor_viewcomm_vacci')
def doctor_viewcomm_vacci():
	data={}
	q="select * from com_vaccination"
	data['view']=select(q)
	return render_template('doctor_viewcom_vacci.html',data=data)
@doctor.route('/doctor_view_gallery')
def doctor_view_gallery():
	data={}
	q="select * from gallery"
	data['view']=select(q)
	return render_template('doctor_view_gallery.html',data=data)
@doctor.route('/doctor_remark',methods=['get','post'])
def doctor_remark():
	data={}
	user_id=request.args['user_id']
	if 'action' in request.args:
		action=request.args['action']
		user_id=request.args['user_id']
	else:
		action=None
	if 'remark' in request.form:
		remark=request.form['remark']
		q="Insert into remark values(null,'%s','%s')"%(user_id,remark)
		insert(q)
		return redirect(url_for('doctor.doctor_pregnant_ladies_details'))
	if action=='delete':
		q="delete from remark where user_id='%s'"%(user_id)
		delete(q)
		return redirect(url_for('doctor.doctor_pregnant_ladies_details'))
	q="select * from remark where user_id='%s'"%(user_id)
	data['view']=select(q)
	return render_template('doctor_remark.html',data=data)
@doctor.route('/doctor_logout')
def doctor_logout():
	
	return redirect(url_for('public.home'))