import os
import requests
from dotenv import load_dotenv

load_dotenv()


def scrape_linkedin_profile(linkedin_profile_url: str, mock: bool = False):
    """

    :param linkedin_profile_url:
    :param mock:
    :return:
    """
    if mock:
        linkedin_profile_url = "https://gist.githubusercontent.com/15priya12/7afbbfa2e348949699b6cd7a9c05c4ba/raw/ae80b8c997508a06c34d69b66548855eef6d54bd/dixit-patel-scrapin.json"
        response = requests.get(
            linkedin_profile_url,
            timeout=10,
        )
        data = response.json()
    else:
        api_endpoint = "https://api.scrapin.io/enrichment/profile"
        params = {
            "apikey": os.environ["SCRAPIN_API_KEY"],
            "linkedInUrl": linkedin_profile_url,
        }
        response = requests.get(
            api_endpoint,
            params=params,
            timeout=10,
        )
        data = response.json().get("person")
        data = {
            k: v
            for k, v in data.items()
            if v not in ([], "", "", None) and k not in ["certifications"]
        }
    return data


if __name__ == "__main__":
    print(
        scrape_linkedin_profile(
            linkedin_profile_url="https://www.linkedin.com/in/priya-jain-9360951b9"
        )
    )
