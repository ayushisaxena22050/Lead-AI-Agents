from crewai import Task

class LeadScorerTask:
    @staticmethod
    def create(agent, context_description):
        print("✅ LLM received by [AgentName]:", agent)
        return Task(
            description=(
                "Analyze each business's website and digital presence from the scraped data. "
                "For each business, assign a lead_conversion_score (0-100) based on factors like: "
                "- Website quality and user experience "
                "- Clear contact information and CTAs "
                "- Mobile responsiveness "
                "- Professional appearance "
                "- Online reviews and presence "
                "Also identify key gaps (e.g., missing CTAs, bad design, poor mobile experience). "
                "Output enriched lead data with: name, website, email, phone, is_active, lead_conversion_score, gap_summary."
            ),
            agent=agent,
            expected_output="A JSON list of enriched leads with scoring and gap summary for each business.",
            verbose=True
        )