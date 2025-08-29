import os
import googlemaps
import os
from dotenv import load_dotenv

load_dotenv()



def get_google_maps_client():
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_MAPS_API_KEY not set in environment")
    return googlemaps.Client(key=api_key)

# ✅ MAIN FUNCTION: Get primary leads
def get_google_maps_businesses(industry, location, num_leads):
    gmaps = get_google_maps_client()
    results = []
    next_page_token = None

    while len(results) < num_leads:
        places_result = gmaps.places(
            query=f"{industry} in {location}",
            page_token=next_page_token
        )
        for place in places_result.get("results", []):
            place_id = place.get("place_id")
            details = gmaps.place(place_id=place_id, fields=[
                "name", "website", "formatted_phone_number", "business_status"
            ])
            info = details.get("result", {})
            if "website" not in info:
                continue
            results.append({
                "business_name": info.get("name"),
                "website": info.get("website"),
                "phone_number": info.get("formatted_phone_number"),
                "email": None,  # Email not provided by API
                "is_active": info.get("business_status") == "OPERATIONAL"
            })
            if len(results) >= num_leads:
                break
        next_page_token = places_result.get("next_page_token")
        if not next_page_token:
            break
    return results

# ✅ SECONDARY FUNCTION: Find competitors nearby with websites
def find_competitors(business_type, location, exclude_name=None, max_results=2):
    gmaps = get_google_maps_client()
    query = f"{business_type}s in {location}"
    response = gmaps.places(query=query)
    results = response.get("results", [])

    competitors = []
    for place in results:
        name = place.get("name")
        place_id = place.get("place_id")

        if exclude_name and exclude_name.lower() in name.lower():
            continue

        details = gmaps.place(place_id=place_id, fields=["name", "website"])
        info = details.get("result", {})
        website = info.get("website")
        if website:
            competitors.append({
                "name": name,
                "website": website
            })
        if len(competitors) >= max_results:
            break

    return competitors

def format_competitor_section(industry, location, exclude_name):
    competitors = find_competitors(industry, location, exclude_name)
    if not competitors:
        return "We couldn’t find any nearby competitors with a strong online presence."

    competitor_lines = [f"- {c['name']} ({c['website']})" for c in competitors]
    return "Some nearby competitors with websites:\n" + "\n".join(competitor_lines)

def build_pitch_prompt(business_type, location, competitor_section):
    return f"""
You are a strategic consultant helping local businesses improve online visibility.

🔴 Respond ONLY in a valid JSON array of dictionaries. Do NOT include any commentary, greetings, explanations, or markdown.
🔴 Each dictionary must include these keys: "business_name", "pitch", "cta".
🔴 Escape all newlines using \\n inside string values. Do not use unescaped line breaks.

Example:
[
  {{
    "business_name": "Example Business",
    "pitch": "Hi Example Team,\\n\\nYour website looks great...\\n\\nRegards, Ayushi",
    "cta": "Schedule a call to discuss"
  }}
]

Now generate 2 JSON pitch objects for businesses of type "{business_type}" located in "{location}", considering these competitors:
{competitor_section}

End all messages with:

Regards,\\nAyushi Saxena\\nFounder @OctaviaX\\n📞 9588895381\\n🌐 https://www.octaviax.in/
"""