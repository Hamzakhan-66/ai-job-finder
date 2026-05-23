import requests

BASE_URL = "https://himalayas.app/jobs/api"


def is_valid_link(link):
    if not link:
        return False

    bad_domains = ["example.com", "example.org"]

    return not any(bad in link for bad in bad_domains)


def fetch_jobs(interest, location=None):

    try:
        response = requests.get(BASE_URL, timeout=10)
        data = response.json()

    except Exception as e:
        print("API Error:", e)
        return []

    jobs = []

    for job in data.get("jobs", []):

        title = job.get("title", "N/A")
        company = job.get("companyName", "N/A")

        # -------------------------
        # Apply Link
        # -------------------------
        apply_link = (
            job.get("applicationLink")
            or job.get("applyUrl")
            or job.get("url")
            or job.get("jobUrl")
        )

        if not is_valid_link(apply_link):
            apply_link = f"https://www.google.com/search?q={title}+{company}+apply"

        # -------------------------
        # Email (if available)
        # -------------------------
        email = (
            job.get("email")
            or job.get("contactEmail")
            or "Not Provided"
        )

        # -------------------------
        # Filter by interest
        # -------------------------
        if interest.lower() in title.lower():
            if (title != "N/A" and company != "N/A" and "example.com" not in apply_link):
                jobs.append({
                    "title": title,
                    "company": company,
                    "link": apply_link,
                    "email": email
                })

    return jobs