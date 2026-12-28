
from fastapi import FastAPI

app = FastAPI()

# API 1: Welcome API
@app.get("/")
def home():
    return 
    {
        "message": "Welcome to Omega Healthcare API"
    }


# API 2: Get all patients
@app.get("/patients")

def get_patients():

    patients = [
        {
            "patient_id": 101,
            "patient_name": "Rahul",
            "age": 30,
            "gender": "Male"
        },
        {
            "patient_id": 102,
            "patient_name": "Priya",
            "age": 25,
            "gender": "Female"
        },
        {
            "patient_id": 103,
            "patient_name": "Amit",
            "age": 35,
            "gender": "Male"
        }
    ]

    return patients
