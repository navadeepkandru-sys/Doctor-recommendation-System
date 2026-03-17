from crewai import Crew, Process
from backend.agents.tasks import create_tasks


class MedicalCrew:

    def run(self, user_input):

        tasks = create_tasks(user_input)

        crew = Crew(
            agents=[t.agent for t in tasks],
            tasks=tasks,

            process=Process.sequential,

            verbose=True
        )

        result = crew.kickoff()

        return result