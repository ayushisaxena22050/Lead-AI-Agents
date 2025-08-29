# leads_generation/agents/pitch_crafter_agent.py
from crewai import Agent


class PitchCrafterAgent:
    @staticmethod
    def create(pitch_prompt: str,llm=None) -> Agent:
        print("✅ LLM received by [AgentName]:", llm)

        return Agent(
            role="Personalized Pitch Crafter",
            goal="Craft highly personalized outreach pitches for each business lead",
            backstory="You're a strategic consultant who helps local businesses grow by improving their online presence through persuasive, tailored messaging.",
            verbose=True,
            allow_delegation=False,
            llm=llm,
            memory=False,
            default_task_prompt=pitch_prompt  # ✅ Injected structured prompt here
        )
