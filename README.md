# 🏥 Hospital Management System

A simple **console-based Python project** built to demonstrate core **Object-Oriented Programming (OOP)** concepts.

## 📌 Features
- Add new patients and doctors
- Book appointments between patients and doctors
- Discharge patients
- View all patients, doctors, and appointments
- Auto-generated unique IDs for patients, doctors, and appointments

## 🧠 OOP Concepts Demonstrated
| Concept        | Where it's used                                                                 |
|----------------|----------------------------------------------------------------------------------|
| Abstraction    | `Person` is an abstract base class (via `ABC` and `@abstractmethod`)             |
| Encapsulation  | Protected attributes (`_name`, `_id`, etc.) accessed through `@property`         |
| Inheritance    | `Patient` and `Doctor` both inherit from `Person`                                |
| Polymorphism   | `display_info()` behaves differently for `Patient`, `Doctor`, and `Appointment`  |

## 🗂️ Project Structure
```
hospital-management-system/
│
├── hospital_management_system.py   # Main application file
└── README.md                       # Project documentation
```

## ▶️ How to Run

1. Make sure Python 3 is installed:
   ```bash
   python3 --version
   ```

2. Clone this repository:
   

3. Run the program:
   ```bash
   python3 hospital_management_system.py
   ```

## 🖥️ Sample Menu
```
========== CITY CARE HOSPITAL ==========
1. Add Patient
2. Add Doctor
3. Book Appointment
4. Discharge Patient
5. View All Patients
6. View All Doctors
7. View All Appointments
8. Exit
=========================================
```

## 🚀 Future Improvements
- Persist data using a database (SQLite) instead of in-memory lists
- Add input validation and unit tests
- Build a GUI or web interface (Flask/Tkinter)

## 📄 License
This project is open source and free to use for learning purposes.
