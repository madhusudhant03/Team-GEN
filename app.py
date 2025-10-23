"""
Team-Gen Appointment Scheduling System
A Flask-based web application for optimal doctor-patient appointment scheduling
"""

from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from scipy.optimize import linear_sum_assignment
import os
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'

# Global data storage
DATES = pd.date_range('2025-10-25', '2025-11-05').strftime('%Y-%m-%d').tolist()
TIME_SLOTS = [f"{hour}:{minute:02d}" for hour in range(8, 17) for minute in (0, 30)]
SPECIALIZATIONS = ['Cardiology', 'Dermatology', 'Orthopedics', 'Pediatrics',
                   'Veterinary Surgery', 'Dentistry', 'General Medicine']

# Initialize data files
def init_data():
    if not os.path.exists('doctors.csv'):
        create_sample_doctors()
    if not os.path.exists('patients.csv'):
        create_sample_patients()
    if not os.path.exists('appointments.csv'):
        # Create empty appointments file
        pd.DataFrame(columns=['Appointment ID', 'Doctor ID', 'Doctor Name', 'Specialization',
                             'Patient ID', 'Patient Name', 'Pet Name', 'Date', 'Time Slot']).to_csv('appointments.csv', index=False)

def create_sample_doctors(num=100):
    """Create sample doctors dataset"""
    random.seed(42)
    doctors = []
    for i in range(num):
        doc_id = f"D{i+1:03d}"
        name = f"Dr. {random.choice(['Alice','Bob','Charlie','Diana','Eve','Frank','Grace','Helen','Ivan','Jack'])} {random.choice(['Smith','Brown','Johnson','Lee','Taylor','Miller'])}"
        spec = random.choice(SPECIALIZATIONS)
        available_dates = random.sample(DATES, k=random.randint(4, 8))
        available_slots = random.sample(TIME_SLOTS, k=random.randint(6, 12))
        doctors.append([doc_id, name, spec, available_dates, available_slots])
    
    doctors_df = pd.DataFrame(doctors, columns=['Doctor ID', 'Name', 'Specialization', 'Available Dates', 'Available Time Slots'])
    doctors_df.to_csv('doctors.csv', index=False)
    return doctors_df

def create_sample_patients(num=500):
    """Create sample patients dataset"""
    random.seed(42)
    pet_names = ['Buddy','Bella','Charlie','Max','Lucy','Luna','Rocky','Daisy','Milo','Coco']
    patients = []
    for i in range(num):
        pid = f"P{i+1:04d}"
        pname = f"{random.choice(['John','Jane','Chris','Alex','Pat','Taylor','Sam','Morgan','Casey','Jamie'])} {random.choice(['Doe','Brown','Lee','Clark','Hall','Davis'])}"
        pet = random.choice(pet_names)
        pref_dates = random.sample(DATES, k=random.randint(2, 5))
        pref_slots = random.sample(TIME_SLOTS, k=random.randint(2, 5))
        patients.append([pid, pname, pet, pref_dates, pref_slots])
    
    patients_df = pd.DataFrame(patients, columns=['Patient ID','Name','Pet Name','Preferred Dates','Preferred Time Slots'])
    patients_df.to_csv('patients.csv', index=False)
    return patients_df

def safe_eval(val):
    """Safely convert string representations to lists"""
    if isinstance(val, str):
        try:
            return eval(val)
        except:
            return [val]
    return val

def run_scheduling_algorithm():
    """Run Hungarian Algorithm for optimal scheduling"""
    doctors_df = pd.read_csv('doctors.csv')
    patients_df = pd.read_csv('patients.csv')
    
    NUM_PATIENTS = len(patients_df)
    NUM_DOCTORS = len(doctors_df)
    
    # Build compatibility matrix
    score_matrix = np.zeros((NUM_PATIENTS, NUM_DOCTORS))
    
    for i, patient in patients_df.iterrows():
        for j, doctor in doctors_df.iterrows():
            patient_dates = safe_eval(patient['Preferred Dates'])
            patient_times = safe_eval(patient['Preferred Time Slots'])
            doctor_dates = safe_eval(doctor['Available Dates'])
            doctor_times = safe_eval(doctor['Available Time Slots'])
            
            date_overlap = len(set(patient_dates) & set(doctor_dates))
            time_overlap = len(set(patient_times) & set(doctor_times))
            score = date_overlap * 2 + time_overlap
            score_matrix[i, j] = score
    
    # Apply Hungarian algorithm
    cost_matrix = -score_matrix
    row_ind, col_ind = linear_sum_assignment(cost_matrix)
    
    appointments = []
    used_slots = set()
    
    for p_idx, d_idx in zip(row_ind, col_ind):
        patient = patients_df.iloc[p_idx]
        doctor = doctors_df.iloc[d_idx]
        
        patient_dates = safe_eval(patient['Preferred Dates'])
        patient_times = safe_eval(patient['Preferred Time Slots'])
        doctor_dates = safe_eval(doctor['Available Dates'])
        doctor_times = safe_eval(doctor['Available Time Slots'])
        
        date_overlap = list(set(patient_dates) & set(doctor_dates))
        time_overlap = list(set(patient_times) & set(doctor_times))
        
        if date_overlap and time_overlap:
            chosen_date = random.choice(date_overlap)
            chosen_time = random.choice(time_overlap)
            slot_key = (doctor['Doctor ID'], chosen_date, chosen_time)
            
            if slot_key not in used_slots:
                used_slots.add(slot_key)
                appointments.append([
                    f"A{len(appointments)+1:04d}",
                    doctor['Doctor ID'],
                    doctor['Name'],
                    doctor['Specialization'],
                    patient['Patient ID'],
                    patient['Name'],
                    patient['Pet Name'],
                    chosen_date,
                    chosen_time
                ])
    
    appointments_df = pd.DataFrame(appointments, columns=[
        'Appointment ID', 'Doctor ID', 'Doctor Name', 'Specialization',
        'Patient ID', 'Patient Name', 'Pet Name', 'Date', 'Time Slot'
    ])
    
    appointments_df.to_csv('appointments.csv', index=False)
    return len(appointments)

# Routes
@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/api/doctors', methods=['GET'])
def get_doctors():
    """Get all doctors"""
    try:
        doctors_df = pd.read_csv('doctors.csv')
        return jsonify(doctors_df.to_dict(orient='records'))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/patients', methods=['GET'])
def get_patients():
    """Get all patients"""
    try:
        patients_df = pd.read_csv('patients.csv')
        return jsonify(patients_df.to_dict(orient='records'))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/appointments', methods=['GET'])
def get_appointments():
    """Get all appointments"""
    try:
        appointments_df = pd.read_csv('appointments.csv')
        return jsonify(appointments_df.to_dict(orient='records'))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/doctor', methods=['POST'])
def add_doctor():
    """Add a new doctor"""
    try:
        data = request.json
        doctors_df = pd.read_csv('doctors.csv')
        
        new_id = f"D{len(doctors_df)+1:03d}"
        new_doctor = {
            'Doctor ID': new_id,
            'Name': data['name'],
            'Specialization': data['specialization'],
            'Available Dates': data['available_dates'],
            'Available Time Slots': data['available_slots']
        }
        
        doctors_df = pd.concat([doctors_df, pd.DataFrame([new_doctor])], ignore_index=True)
        doctors_df.to_csv('doctors.csv', index=False)
        
        return jsonify({'success': True, 'doctor_id': new_id})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/patient', methods=['POST'])
def add_patient():
    """Add a new patient"""
    try:
        data = request.json
        patients_df = pd.read_csv('patients.csv')
        
        new_id = f"P{len(patients_df)+1:04d}"
        new_patient = {
            'Patient ID': new_id,
            'Name': data['name'],
            'Pet Name': data['pet_name'],
            'Preferred Dates': data['preferred_dates'],
            'Preferred Time Slots': data['preferred_slots']
        }
        
        patients_df = pd.concat([patients_df, pd.DataFrame([new_patient])], ignore_index=True)
        patients_df.to_csv('patients.csv', index=False)
        
        return jsonify({'success': True, 'patient_id': new_id})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/schedule', methods=['POST'])
def schedule_appointments():
    """Run the scheduling algorithm"""
    try:
        count = run_scheduling_algorithm()
        return jsonify({'success': True, 'appointments_created': count})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get system statistics"""
    try:
        doctors_df = pd.read_csv('doctors.csv')
        patients_df = pd.read_csv('patients.csv')
        appointments_df = pd.read_csv('appointments.csv')
        
        stats = {
            'total_doctors': len(doctors_df),
            'total_patients': len(patients_df),
            'total_appointments': len(appointments_df),
            'specializations': SPECIALIZATIONS,
            'available_dates': DATES,
            'time_slots': TIME_SLOTS
        }
        
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/export/<data_type>')
def export_data(data_type):
    """Export data as CSV"""
    try:
        filename = f'{data_type}.csv'
        if os.path.exists(filename):
            return send_file(filename, as_attachment=True)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Initialize data on startup
    init_data()
    
    # Run the app
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)

