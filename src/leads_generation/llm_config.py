from crewai.llm import LLM
import os
import time

# ✅ Gemini LLM
class GeminiLLM(LLM):
    def __init__(self):
        super().__init__(
            model="gemini/gemini-1.5-flash",
            provider="google",
            api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.7,
        )
        # Set these manually so RetryWithFallback can use them
        self.model_name = "gemini/gemini-1.5-flash"
        self.provider_name = "google"
        self.api_key_value = os.getenv("GEMINI_API_KEY")

# ✅ Groq LLM
class GroqLLM(LLM):
    def __init__(self):
        super().__init__(
            model="groq/llama3-70b-8192",
            api_key=os.getenv("GROQ_API_KEY"),
            temperature=0.7,
        )
        self.model_name = "llama3-70b-8192"
        self.provider_name = "groq"
        self.api_key_value = os.getenv("GROQ_API_KEY")

# ✅ Retry + Fallback that mimics an LLM
# ✅ Retry wrapper with fallback
class RetryWithFallbackLLM(LLM):
    def __init__(self, primary_llm, fallback_llm):
        self.primary = primary_llm
        self.fallback = fallback_llm

        # Required by CrewAI
        self.model = primary_llm.model_name
        self.provider = primary_llm.provider_name
        self.api_key = primary_llm.api_key_value
        self.temperature = primary_llm.temperature

    def call(self, messages, **kwargs):
        retries = 3
        delay = 2
        for attempt in range(retries):
            try:
                print(f"💬 Trying {self.primary.provider_name}...")
                return self.primary.call(messages, **kwargs)
            except Exception as e:
                err_str = str(e).lower()
                if any(k in err_str for k in ["503", "overloaded", "unavailable"]):
                    print(f"🕐 {self.primary.provider_name} overloaded (attempt {attempt + 1}). Retrying in {delay}s...")
                    time.sleep(delay)
                    delay *= 2
                else:
                    raise e
        print(f"⚠️ {self.primary.provider_name} failed after retries. Switching to {self.fallback.provider_name}...")
        return self.fallback.call(messages, **kwargs)

# ✅ Final export
llm = RetryWithFallbackLLM(primary_llm=GroqLLM(), fallback_llm=GeminiLLM())
