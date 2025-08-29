# leads_generation/crew.py

import os
from dotenv import load_dotenv
from crewai import Crew, Process

from .agents.lead_scraper_agent import LeadScraperAgent
from .agents.lead_scorer_agent import LeadScorerAgent
from .agents.pitch_crafter_agent import PitchCrafterAgent

from .tasks.lead_scraper_task import LeadScraperTask
from .tasks.lead_scorer_task import LeadScorerTask
from .tasks.pitch_crafter_task import PitchCrafterTask

from .tools.google_maps_tool import google_maps_scraper
from .utils import format_competitor_section, build_pitch_prompt
from .llm_config import llm  # ✅ Shared Gemini + Groq Fallback LLM wrapper

# Load environment variables
load_dotenv()

class LeadsGeneration:
    """LeadsGeneration crew"""

    def __init__(self) -> None:
        self._input_context = {}  # 🧠 Holds user inputs for export and enrichment
        self._pitch_prompt = ""   # 🧠 Holds the dynamically constructed pitch prompt

    def get_input_context(self):
        """Expose user inputs to main.py for exporting, enrichment, etc."""
        return self._input_context

    def crew(self) -> Crew:
        """Creates the LeadsGeneration crew"""
        self._agents = self.agents()
        return Crew(
            agents=self._agents,
            tasks=self.tasks(),
            process=Process.sequential,
            verbose=True,
            output_log_file="crew_output.log"
        )

    def agents(self):
        """Create all agents"""

        print("\n🎯 Lead Generation Setup")
        print("-" * 30)
        industry = input("Enter the industry to target (e.g., 'restaurants', 'dentists'): ").strip()
        location = input("Enter the location/area (e.g., 'New York, NY'): ").strip()

        # Ask for number of leads
        while True:
            try:
                num_leads = int(input("Enter the number of leads to generate (1–20): ").strip())
                if 1 <= num_leads <= 20:
                    break
                else:
                    print("Please enter a number between 1 and 20")
            except ValueError:
                print("❌ Please enter a valid number.")

        # Store user inputs
        self._input_context = {
            "industry": industry,
            "location": location,
            "num_leads": num_leads
        }

        # Build pitch prompt with competitors
        competitor_section = format_competitor_section(industry, location, exclude_name=None)
        self._pitch_prompt = build_pitch_prompt(industry, location, competitor_section)

        return [
            LeadScraperAgent.create(tools=[google_maps_scraper], llm=llm),
            LeadScorerAgent.create(llm=llm),
            PitchCrafterAgent.create(self._pitch_prompt, llm=llm)
        ]

    def tasks(self):
        """Create all tasks"""
        industry = self._input_context["industry"]
        location = self._input_context["location"]
        num_leads = self._input_context["num_leads"]

        return [
            LeadScraperTask.create(self._agents[0], industry, location, num_leads),
            LeadScorerTask.create(self._agents[1], "Use the scraped leads from the previous task"),
            PitchCrafterTask.create(self._agents[2], self._pitch_prompt)
        ]


# CLI Entrypoint
def run_crew():
    crew = LeadsGeneration()
    result = crew.crew().kickoff()
    print("\nFinal Output:")
    print(result)
    return result

if __name__ == "__main__":
    run_crew()
