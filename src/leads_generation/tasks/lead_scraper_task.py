from crewai import Task

class LeadScraperTask:
    @staticmethod
    def create(agent, industry, location, num_leads):
        print("✅ LLM received by [AgentName]:", agent)
        return Task(
            description=(
                f"Use the google_maps_scraper tool to find {num_leads} '{industry}' businesses in '{location}'. "
                f"Call the tool with these parameters: industry='{industry}', location='{location}', num_leads={num_leads}. "
                "Filter out any businesses without websites. "
                "Return a clean JSON list with business name, website, phone number, email (if available), and is_active status."
            ),
            agent=agent,
            expected_output=(
                "A JSON list of businesses with the following structure: "
                "[{\"business_name\": \"...\", \"website\": \"...\", \"phone_number\": \"...\", \"email\": \"...\", \"is_active\": true/false}]"
            ),
            verbose=True
        )