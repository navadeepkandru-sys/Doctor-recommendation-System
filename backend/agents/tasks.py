from crewai import Task
from backend.agents.symptom_agent import symptom_agent
from backend.agents.specialty_agent import specialty_agent
from backend.agents.doctor_agent import doctor_agent
from backend.agents.scheduling_agent import scheduling_agent


def create_tasks(user_input):

    symptom_task = Task(
        description=f"Extract medical symptoms from: {user_input}",
        agent=symptom_agent
    )

    specialty_task = Task(
        description="Determine the correct medical specialty based on symptoms",
        agent=specialty_agent
    )

    doctor_task = Task(
        description="Recommend a doctor based on the predicted specialty",
        agent=doctor_agent
    )

    appointment_task = Task(
        description="Schedule an appointment with the recommended doctor",
        agent=scheduling_agent
    )

    return [symptom_task, specialty_task, doctor_task, appointment_task]