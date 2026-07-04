"""
Hospital Management System
A simple console-based Python project demonstrating core OOP concepts:
  - Abstraction   -> Person is an abstract base class
  - Encapsulation -> private attributes with getters/setters
  - Inheritance   -> Patient and Doctor inherit from Person
  - Polymorphism  -> display_info() behaves differently per class
"""

from abc import ABC, abstractmethod
from datetime import datetime
import itertools



# ABSTRACTION: Base class that cannot be instantiated directly


class Person(ABC):
    _id_counter = itertools.count(1)

    def __init__(self, name, age, gender):
        self._id = next(Person._id_counter)      # encapsulated (protected) attribute
        self._name = name
        self._age = age
        self._gender = gender

    # --- Encapsulation: controlled access via properties ---
    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value

    @abstractmethod
    def display_info(self):
        """Must be implemented by every subclass (Polymorphism)."""
        pass



# INHERITANCE + POLYMORPHISM: Patient

class Patient(Person):
    def __init__(self, name, age, gender, disease):
        super().__init__(name, age, gender)
        self._disease = disease
        self._admitted = True
        self._assigned_doctor = None

    def assign_doctor(self, doctor):
        self._assigned_doctor = doctor

    def discharge(self):
        self._admitted = False

    def display_info(self):
        status = "Admitted" if self._admitted else "Discharged"
        doctor = self._assigned_doctor.name if self._assigned_doctor else "Not Assigned"
        return (f"[Patient #{self._id}] {self._name} | Age: {self._age} | "
                f"Gender: {self._gender} | Disease: {self._disease} | "
                f"Doctor: {doctor} | Status: {status}")


# INHERITANCE + POLYMORPHISM: Doctor

class Doctor(Person):
    def __init__(self, name, age, gender, specialization):
        super().__init__(name, age, gender)
        self._specialization = specialization
        self._patients = []

    def add_patient(self, patient):
        self._patients.append(patient)

    def display_info(self):
        return (f"[Doctor #{self._id}] Dr. {self._name} | Age: {self._age} | "
                f"Gender: {self._gender} | Specialization: {self._specialization} | "
                f"Patients Assigned: {len(self._patients)}")


# Appointment: simple supporting class

class Appointment:
    _id_counter = itertools.count(1)

    def __init__(self, patient, doctor):
        self.id = next(Appointment._id_counter)
        self.patient = patient
        self.doctor = doctor
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    def display_info(self):
        return (f"[Appointment #{self.id}] {self.patient.name} with "
                f"Dr. {self.doctor.name} on {self.timestamp}")



# Hospital: manages everything (aggregation of Person/Appointment objects)

class Hospital:
    def __init__(self, name):
        self.name = name
        self.patients = []
        self.doctors = []
        self.appointments = []

    def add_patient(self, name, age, gender, disease):
        patient = Patient(name, age, gender, disease)
        self.patients.append(patient)
        print(f"✔ Patient added successfully with ID {patient.id}")
        return patient

    def add_doctor(self, name, age, gender, specialization):
        doctor = Doctor(name, age, gender, specialization)
        self.doctors.append(doctor)
        print(f"✔ Doctor added successfully with ID {doctor.id}")
        return doctor

    def book_appointment(self, patient_id, doctor_id):
        patient = self._find_by_id(self.patients, patient_id)
        doctor = self._find_by_id(self.doctors, doctor_id)

        if not patient:
            print("✘ Patient not found.")
            return
        if not doctor:
            print("✘ Doctor not found.")
            return

        patient.assign_doctor(doctor)
        doctor.add_patient(patient)
        appt = Appointment(patient, doctor)
        self.appointments.append(appt)
        print(f"✔ Appointment booked: {appt.display_info()}")

    def discharge_patient(self, patient_id):
        patient = self._find_by_id(self.patients, patient_id)
        if patient:
            patient.discharge()
            print(f"✔ Patient #{patient_id} discharged.")
        else:
            print("✘ Patient not found.")

    def list_patients(self):
        if not self.patients:
            print("No patients registered.")
        for p in self.patients:
            print(p.display_info())          # Polymorphism in action

    def list_doctors(self):
        if not self.doctors:
            print("No doctors registered.")
        for d in self.doctors:
            print(d.display_info())          # Polymorphism in action

    def list_appointments(self):
        if not self.appointments:
            print("No appointments booked.")
        for a in self.appointments:
            print(a.display_info())

    @staticmethod
    def _find_by_id(collection, person_id):
        for item in collection:
            if item.id == person_id:
                return item
        return None



# Console Menu (entry point)

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    hospital = Hospital("City Care Hospital")

    menu = """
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
"""

    while True:
        print(menu)
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            name = input("Patient name: ")
            age = get_int("Age: ")
            gender = input("Gender: ")
            disease = input("Disease/Reason for visit: ")
            hospital.add_patient(name, age, gender, disease)

        elif choice == "2":
            name = input("Doctor name: ")
            age = get_int("Age: ")
            gender = input("Gender: ")
            spec = input("Specialization: ")
            hospital.add_doctor(name, age, gender, spec)

        elif choice == "3":
            pid = get_int("Patient ID: ")
            did = get_int("Doctor ID: ")
            hospital.book_appointment(pid, did)

        elif choice == "4":
            pid = get_int("Patient ID to discharge: ")
            hospital.discharge_patient(pid)

        elif choice == "5":
            print("\n--- Patients ---")
            hospital.list_patients()

        elif choice == "6":
            print("\n--- Doctors ---")
            hospital.list_doctors()

        elif choice == "7":
            print("\n--- Appointments ---")
            hospital.list_appointments()

        elif choice == "8":
            print("Thank you for using City Care Hospital System. Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()