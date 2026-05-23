from job_scraper import fetch_jobs
from ai_engine import analyze_jobs

def main():
    print("\n🔥 AI Autonomous Job Finder\n")
    interest = input("Which job  you are looking for?:- ")
    skills = input("your skill (comma seperated):- ")
    experience = input("your experience:- ")

    print("\n⏳ Searching real jobs...\n")
    jobs = fetch_jobs()

    print("\n Analysing your profile and finding suitable jobs please wait....\n")

    result = analyze_jobs(
        skills,
        experience,
        interest,
        jobs
    )

    print("\n===================")
    print(result)
    print("\n===================")

if __name__ == "__main__":
    main()