from crewai.tools import tool
import json
from ..utils import get_google_maps_businesses

@tool
def google_maps_scraper(industry: str, location: str, num_leads: int = 10) -> str:
    """
    Scrapes business data from Google Maps for a specific industry and location.
    
    Args:
        industry: The type of business to search for (e.g., 'restaurants', 'dentists')
        location: The location to search in (e.g., 'New York, NY')
        num_leads: Number of business leads to retrieve (default: 10)
        
    Returns:
        JSON string containing list of businesses with name, website, phone, email, and active status
    """
    try:
        businesses = get_google_maps_businesses(industry, location, num_leads)
        return json.dumps(businesses, indent=2)
    except Exception as e:
        return f"Error scraping Google Maps: {str(e)}"