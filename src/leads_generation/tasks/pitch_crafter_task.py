from crewai import Task

class PitchCrafterTask:
    @staticmethod
    def create(agent, prompt):
        print(f"🔍 Running PitchCrafterTask with prompt: {prompt}")
        return Task(
            description="Craft personalized cold email pitches for each business using the structure and CTA provided.",
            prompt=prompt,  # ✅ This should come from build_pitch_prompt()
            agent=agent,
            expected_output="A JSON list of leads with personalized, ready-to-send pitches for each business.",
            verbose=True
        )
