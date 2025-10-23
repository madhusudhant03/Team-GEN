# 🏥 Team-Gen - Intelligent Appointment Scheduling System

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Online-success?style=for-the-badge)](https://sylvatic-danille-cleistocarpous.ngrok-free.dev/)
[![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-black?style=for-the-badge&logo=flask)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

> **🌐 Live Application:** [https://sylvatic-danille-cleistocarpous.ngrok-free.dev/](https://sylvatic-danille-cleistocarpous.ngrok-free.dev/)

An intelligent appointment scheduling system that uses the **Hungarian Algorithm** to optimally match patients with doctors based on availability, specializations, and preferences.

---

## 📋 Table of Contents

- [About](#about)
- [Live Demo](#live-demo)
- [Features](#features)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Algorithm](#algorithm)
- [Screenshots](#screenshots)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 About

**Team-Gen** is a web-based appointment scheduling system designed for healthcare facilities including:
- Medical clinics
- Veterinary practices
- Dental offices
- General healthcare providers

The system uses the **Hungarian Algorithm** (Kuhn-Munkres algorithm) to find the optimal assignment of patients to doctors, ensuring maximum satisfaction for both parties while avoiding scheduling conflicts.

### Key Benefits:
- ✅ **Automated Scheduling** - No manual coordination needed
- ✅ **Optimal Matching** - Algorithm ensures best possible appointments
- ✅ **Conflict-Free** - No double-booking of time slots
- ✅ **Easy to Use** - Modern, intuitive web interface
- ✅ **Real-time Updates** - Instant dashboard statistics
- ✅ **Data Export** - Export data as CSV for analysis

---

## 🌐 Live Demo

**🚀 Try it now:** [https://sylvatic-danille-cleistocarpous.ngrok-free.dev/](https://sylvatic-danille-cleistocarpous.ngrok-free.dev/)

The application is currently live and accessible from anywhere in the world. You can:
- View the dashboard with statistics
- Browse sample doctors and patients (auto-generated)
- Add new doctors and patients
- Run the scheduler to create optimal appointments
- Export data as CSV files

---

## ✨ Features

### Core Functionality
- 👨‍⚕️ **Doctor Management**
  - Add doctors with specializations (Cardiology, Dermatology, Orthopedics, etc.)
  - Set available dates and time slots
  - View all registered doctors
  - Export doctor data

- 👥 **Patient Management**
  - Register patients with their pet information
  - Set preferred appointment dates and times
  - View all registered patients
  - Export patient data

- 📊 **Intelligent Scheduling**
  - One-click scheduling using Hungarian Algorithm
  - Optimizes for maximum patient-doctor compatibility
  - Prevents double-booking automatically
  - Considers both date and time preferences

- 📈 **Dashboard & Analytics**
  - Real-time statistics (total doctors, patients, appointments)
  - Visual appointment overview
  - Quick access to all system functions

- 📥 **Data Management**
  - Export all data as CSV files
  - Auto-generates sample data on first run
  - Persistent storage in CSV format

### User Interface
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile
- 🎨 **Modern UI** - Clean, professional interface
- ⚡ **Fast & Lightweight** - No heavy frameworks
- 🔄 **Real-time Updates** - Dynamic data loading without page refresh

---

## 🔍 How It Works

### The Scheduling Process

1. **Data Input**
   - Doctors register with their specializations and availability
   - Patients register with their preferred dates and time slots

2. **Algorithm Execution**
   - System builds a compatibility matrix scoring each patient-doctor pair
   - Hungarian Algorithm finds the optimal assignment
   - Conflicts are automatically resolved

3. **Appointment Creation**
   - System assigns specific dates and times based on mutual availability
   - Each appointment is unique (no double-booking)
   - Results are displayed immediately

4. **Results**
   - View all scheduled appointments
   - Export for record-keeping
   - Re-run scheduler as needed

### Compatibility Scoring

The system scores each patient-doctor pair based on:
- **Date Overlap**: Number of mutually available dates (weighted 2x)
- **Time Slot Overlap**: Number of mutually available time slots
- **Total Score**: `(date_overlap × 2) + time_overlap`

Higher scores indicate better matches, which the algorithm prioritizes.

---

## 🛠️ Tech Stack

### Backend
- **Python 3.11+** - Core programming language
- **Flask 3.0** - Web framework for API and routing
- **Pandas** - Data manipulation and CSV handling
- **NumPy** - Numerical computations
- **SciPy** - Hungarian Algorithm implementation
- **Gunicorn** - WSGI server for production (optional)

### Frontend
- **HTML5** - Structure and semantic markup
- **CSS3** - Styling with modern flexbox/grid layouts
- **JavaScript (Vanilla)** - Interactive functionality, AJAX calls

### Data Storage
- **CSV Files** - Lightweight, portable data storage
  - `doctors.csv` - Doctor records
  - `patients.csv` - Patient records
  - `appointments.csv` - Scheduled appointments

### Deployment
- **ngrok** - Secure tunneling for local development
- **Flask Development Server** - Local testing

---

## 📦 Installation

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### Quick Setup

#### Windows:
```bash
# Run the setup script
setup.bat

# Start the application
python app.py
```

#### macOS/Linux:
```bash
# Make setup script executable
chmod +x setup.sh

# Run setup
./setup.sh

# Start the application
python app.py
```

### Manual Installation

1. **Clone or download the repository**
   ```bash
   cd team-gen
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open browser**
   ```
   http://localhost:5000
   ```

---

## 🚀 Usage

### Running Locally

1. Start the Flask server:
   ```bash
   python app.py
   ```

2. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

3. The system will auto-generate sample data (100 doctors, 500 patients) on first run

### Using the System

#### Add a Doctor:
1. Click the **"Doctors"** tab
2. Click **"+ Add New Doctor"**
3. Fill in:
   - Doctor name (e.g., "Dr. John Smith")
   - Specialization (select from dropdown)
   - Available dates (multi-select)
   - Available time slots (multi-select)
4. Click **"Save Doctor"**

#### Add a Patient:
1. Click the **"Patients"** tab
2. Click **"+ Add New Patient"**
3. Fill in:
   - Patient name
   - Pet name
   - Preferred dates (multi-select)
   - Preferred time slots (multi-select)
4. Click **"Save Patient"**

#### Run the Scheduler:
1. Click the **"Run Scheduler"** tab
2. Click **"🚀 Run Scheduler Now"**
3. Wait for the algorithm to complete (usually < 1 second)
4. View results in the **"Appointments"** tab

#### Export Data:
1. Navigate to any tab (Doctors/Patients/Appointments)
2. Click the **"Export CSV"** button
3. File will download to your computer

---

## 📡 API Endpoints

### Statistics
```http
GET /api/stats
```
Returns system statistics including total doctors, patients, appointments, available dates, and time slots.

**Response:**
```json
{
  "total_doctors": 100,
  "total_patients": 500,
  "total_appointments": 95,
  "specializations": ["Cardiology", "Dermatology", ...],
  "available_dates": ["2025-10-25", "2025-10-26", ...],
  "time_slots": ["08:00", "08:30", ...]
}
```

### Doctors
```http
GET /api/doctors
```
Get all doctors.

```http
POST /api/doctor
Content-Type: application/json

{
  "name": "Dr. Jane Smith",
  "specialization": "Cardiology",
  "available_dates": ["2025-10-25", "2025-10-26"],
  "available_slots": ["09:00", "10:00", "11:00"]
}
```
Add a new doctor.

### Patients
```http
GET /api/patients
```
Get all patients.

```http
POST /api/patient
Content-Type: application/json

{
  "name": "John Doe",
  "pet_name": "Buddy",
  "preferred_dates": ["2025-10-25"],
  "preferred_slots": ["09:00", "10:00"]
}
```
Add a new patient.

### Appointments
```http
GET /api/appointments
```
Get all scheduled appointments.

```http
POST /api/schedule
```
Run the scheduling algorithm to create appointments.

**Response:**
```json
{
  "success": true,
  "appointments_created": 95
}
```

### Export
```http
GET /api/export/{data_type}
```
Export data as CSV. `data_type` can be: `doctors`, `patients`, or `appointments`.

---

## 🧮 Algorithm

### Hungarian Algorithm (Kuhn-Munkres)

The system uses the **Hungarian Algorithm** for optimal assignment problems:

1. **Input**: 
   - M patients, N doctors
   - Compatibility score for each patient-doctor pair

2. **Process**:
   - Build M×N cost matrix (negative of compatibility scores)
   - Apply Hungarian Algorithm to minimize total cost (maximize compatibility)
   - Find unique one-to-one assignments

3. **Output**:
   - Optimal patient-doctor assignments
   - Specific dates and times based on mutual availability

### Complexity
- **Time**: O(n³) where n = max(M, N)
- **Space**: O(M × N) for the cost matrix

### Why Hungarian Algorithm?
- ✅ Guaranteed optimal solution
- ✅ Polynomial time complexity
- ✅ Well-suited for assignment problems
- ✅ Handles unbalanced problems (M ≠ N)

---

## 📸 Screenshots

### Dashboard
The main dashboard shows real-time statistics and quick navigation to all features.

![Dashboard](https://sylvatic-danille-cleistocarpous.ngrok-free.dev/)

### Doctor Management
Add and manage doctors with their specializations and availability.

### Patient Registration
Register patients with their preferences for appointment scheduling.

### Appointments View
View all scheduled appointments with complete details.

---

## 📁 Project Structure

```
team-gen/
│
├── app.py                      # Main Flask application (275 lines)
├── wsgi.py                     # WSGI entry point for production
│
├── templates/
│   └── index.html              # Main web interface
│
├── static/
│   ├── style.css               # Application styling
│   └── script.js               # Frontend JavaScript
│
├── requirements.txt            # Python dependencies
├── setup.sh                    # Unix/Linux setup script
├── setup.bat                   # Windows setup script
├── LICENSE                     # MIT License
│
├── doctors.csv                 # Doctor data (auto-generated)
├── patients.csv                # Patient data (auto-generated)
├── appointments.csv            # Appointment data (generated by scheduler)
│
├── schedulingAppointment.ipynb # Original Jupyter notebook (reference)
│
├── EFI/                        # Boot files (legacy)
│   ├── Boot/
│   └── Team-Gen/
│
└── README.md                   # This file
```

---

## 🎓 Algorithm Details

### Compatibility Matrix Calculation

```python
for each patient P:
    for each doctor D:
        date_overlap = count(P.dates ∩ D.dates)
        time_overlap = count(P.times ∩ D.times)
        score[P][D] = (date_overlap × 2) + time_overlap
```

### Assignment Process

```python
cost_matrix = -score_matrix  # Minimize cost = maximize score
row_indices, col_indices = hungarian_algorithm(cost_matrix)

for patient_idx, doctor_idx in zip(row_indices, col_indices):
    if compatibility > 0:
        assign appointment(patient_idx, doctor_idx)
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/AmazingFeature`
3. **Commit your changes**: `git commit -m 'Add some AmazingFeature'`
4. **Push to the branch**: `git push origin feature/AmazingFeature`
5. **Open a Pull Request**

### Ideas for Contributions:
- Database integration (PostgreSQL, MySQL)
- User authentication system
- Email/SMS notifications
- Calendar integration (Google Calendar, Outlook)
- Advanced analytics dashboard
- Multi-language support
- Unit tests and integration tests
- API documentation with Swagger

---

## 📝 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

```
Copyright (c) 2025 Team-Gen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 👥 Authors

- **RGUKT Student** - *Initial work and development*
- Email: b200267@rgukt.ac.in

---

## 🙏 Acknowledgments

- **Hungarian Algorithm** implementation via SciPy library
- **Flask** web framework for rapid development
- **Pandas** for efficient data manipulation
- Open source community for inspiration and tools

---

## 📞 Support

- 🌐 **Live Demo**: [https://sylvatic-danille-cleistocarpous.ngrok-free.dev/](https://sylvatic-danille-cleistocarpous.ngrok-free.dev/)
- 📧 **Email**: b200267@rgukt.ac.in
- 🐛 **Issues**: Create an issue in the repository
- 💬 **Discussions**: Open a discussion for questions

---

## 🚀 Future Roadmap

- [ ] Database integration (PostgreSQL/MySQL)
- [ ] User authentication and role-based access
- [ ] Email notifications for appointments
- [ ] SMS reminders (Twilio integration)
- [ ] Calendar synchronization (Google Calendar, Outlook)
- [ ] Advanced analytics and reporting
- [ ] Mobile application (React Native/Flutter)
- [ ] Payment processing integration
- [ ] Multi-language support
- [ ] Dark mode theme

---

## 📊 Statistics

- **Lines of Code**: ~1,500
- **Python Version**: 3.11+
- **Dependencies**: 7 core packages
- **API Endpoints**: 10
- **Supported Specializations**: 7
- **Time Slots per Day**: 18 (8 AM - 5 PM, 30-min intervals)

---

## ⚡ Quick Links

- 🌐 **Live Application**: [https://sylvatic-danille-cleistocarpous.ngrok-free.dev/](https://sylvatic-danille-cleistocarpous.ngrok-free.dev/)
- 📖 **Documentation**: This README
- 🐛 **Report Bug**: Create an issue
- 💡 **Request Feature**: Open a discussion
- 🤝 **Contribute**: See [Contributing](#contributing)

---

<div align="center">

**Made with ❤️ using Python, Flask, and the Hungarian Algorithm**

[⬆ Back to Top](#-team-gen---intelligent-appointment-scheduling-system)

</div>

