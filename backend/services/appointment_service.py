from datetime import datetime


class AppointmentService:

    def book(self, doctor, time_slot):

        return {
            "doctor": doctor,
            "time": time_slot,
            "status": "confirmed",
            "booked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }