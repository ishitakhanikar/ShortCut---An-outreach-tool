
import requests 
from urllib.parse import urlparse
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
import urllib.parse
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# model_id = "microsoft/Phi-3-mini-4k-instruct"
model_id = "Qwen/Qwen2.5-1.5B-Instruct"

load_dotenv()

app = FastAPI()

parser = StrOutputParser()
parserjson = JsonOutputParser()

base_llm = HuggingFacePipeline.from_model_id(
    model_id=model_id,
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 80,
        "do_sample": False
    },
    model_kwargs={
        "device_map": "auto",
        "dtype": "auto"
    }
)

model = ChatHuggingFace(llm=base_llm)



# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Next.js default ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class EmailRequest(BaseModel):
    fullName: str
    companyName: str
    mentorId: str
    week: str

# Response model
class EmailResponse(BaseModel):
    emailContent: str
    mailtoLink: str
    emailGuesses: list[str]
    success: bool
    message: str

def get_employee_info(full_name: str, company: str):
    """Extract employee info and find company domain"""
    parts = full_name.strip().split()
    
    first = parts[0]
    last = parts[-1]
    middle = ''.join(parts[1:-1])

    # Domain search
    serpapi_key = os.getenv("SERPAPI_KEY")
    if not serpapi_key:
        raise ValueError("SERPAPI_API_KEY is not set")
    params = {
        "engine": "google",
        "q": f"\"{company}\" official website",
        "api_key": serpapi_key
    }

    try:
        response = requests.get("https://serpapi.com/search",params=params,timeout=10)
        response.raise_for_status()
        data = response.json()

        try:
            link = data["organic_results"][0]["link"]
            domain = urlparse(link).netloc.replace("www.", "")
        except (KeyError, IndexError, TypeError):
            domain = company.lower().replace(" ", "") + ".com"
    except requests.RequestException:
        domain = company.lower().replace(" ", "") + ".com"

    employee_details = {
        'first': first,
        'last': last,
        'company': company,
        'company_domain': domain
    }

    return employee_details

def score_email(email: str, first: str, last: str) -> int:
    score = 0
    local = email.split("@")[0].lower()
    first = first.lower()
    last = last.lower()

    if f"{first}.{last}" in local:
        score += 5
    elif local == first:
        score += 4
    elif local.startswith(first[0]) and last in local:
        score += 3
    elif last in local:
        score += 2

    if any(char.isdigit() for char in local):
        score -= 2
    if "_" in local or "-" in local:
        score -= 1

    return score

EMAIL_PROMPT = PromptTemplate.from_template("""
You are an Email Enrichment Model.

Given:
- First name: {first},
- Last name: {last}
- Company domain: {company_domain}

Task:
Generate all realistic corporate email ID patterns for this person
using common global formats (first.last@domain
firstname.lastname@domain
f.lastname@domain
first@domain
lastname@domain
first_last@domain
firstname_lastname@domain
first-lastname@domain
firstname-lastname@domain
firstinitiallastname@domain
firstname.lastinitial@domain
lastname.first@domain
lastnamefirstname@domain)
                                            
Return JSON ONLY in the following format:

{{"email_guesses": [
     "{{email_1}}",
     "{{email_2}}",
     "{{email_3}}"
  ]
}}
  
""")

def choose_week(x):
    """Generate email content based on week number"""
    first = x['first']
    last = x['last']
    company = x['company']
    week = int(x['week'])
    
    if week == 1:
        prompt = PromptTemplate.from_template("""
    Dear {first} {last},

    Greetings of the day from Manipal Institute of Technology (MIT), Bengaluru!

    Hope you are doing well.
 
    We are pleased to introduce you to the Manipal Academy of Higher Education, Bengaluru
    (MAHE B'LRU), a prestigious campus established in 2021. In just a few years, we have
    established ourselves as a key educational hub in the vibrant city of Bengaluru,
    offering a diverse and contemporary range of programs.

    At the forefront of our offerings is the Manipal Institute of Technology (MIT), Bengaluru,
    which is dedicated to nurturing future leaders who are digitally savvy, analytically
    strong, and socially responsible. As part of our vision, we are committed to building
    and maintaining mutually beneficial relationships with the industry through our
    Campus Connect Program.

    We would like to invite you to be a part of our Campus Connect Program in terms of the
    following:
  
        -Guest Lectures
        -Live Projects
        -Summer Internships
        -Final Placement
        -Competitions

    Here's a brief about our campus, its achievements, and the programs offered:

        -It is a flagship campus, an Institution of Eminence, located in the heart of Bengaluru.
        -It is accredited with A++ grade by NAAC.
        -It is ranked 4th in India according to the National Institutional Ranking Framework (NIRF) 2024.
        -It is ranked 2nd in India's Best Private Multidisciplinary Universities 2024, according to Education World.
        -It is ranked 1st in India's Top Deemed Multidisciplinary University 2024 by Careers360, Outlook, and THEWEEK.

    For more information about our campus, please visit
    MAHE Bengaluru's Website.

    We would be honoured to discuss the Campus Connect Program further and explore how
    we can collaborate. Kindly confirm your availability for a brief 15-minute meeting,
    and we will gladly schedule it at your convenience.

    We look forward to strengthening our partnership with {company} and welcoming you
    during our Placement Season this year.
    """)
    elif week == 3:
        prompt = PromptTemplate.from_template("""
    Dear {first} {last},

    I hope this email finds you well. Following up on my previous emails, I wanted to
    reiterate our invitation to collaborate with Manipal Institute of Technology (MIT),
    Bengaluru, through our Campus Connect Program.

    As shared earlier, the program includes opportunities for guest lectures, live projects,
    internships, placements, and competitions. With MIT Bengaluru's strong focus on
    fostering industry-ready professionals, we believe this partnership could be mutually
    beneficial.

    Please let me know a convenient time for a brief 15-minute discussion, and we'd be
    happy to schedule it accordingly.

    Looking forward to your response.
""")
    else:
        prompt = PromptTemplate.from_template("""
    Dear {first} {last},
  
    Greetings from Manipal Institute of Technology (MIT), Bengaluru!

    I hope this email finds you well. I am writing to follow up on my earlier email regarding
    the Campus Connect Program at Manipal Institute of Technology (MIT), Bengaluru.

    We are excited about the opportunity to collaborate and explore mutually beneficial
    engagements such as guest lectures, live projects, summer internships, final placements,
    and competitions.

    As a quick recap:

      MAHE Bengaluru is an Institution of Eminence and a leading multidisciplinary university
      in India, consistently ranked among the top private universities by NIRF, Education World,
      and Careers360.

      MIT Bengaluru, as a flagship institute of MAHE, strives to build impactful industry
      collaborations through programs like guest lectures, internships, live projects,
      and placements.

    We would love the opportunity to connect for a brief 15-minute meeting to discuss
    potential synergies and ways to collaborate under the Campus Connect Program.
    Kindly share your availability, and we will schedule the meeting at your convenience.

    Looking forward to your response.
    """)

    html_email = prompt.format(first=first, last=last, company=company)
    return html_email


#====chains======
chain_to_find_possible_ids = EMAIL_PROMPT | model | parserjson
chain_to_give_mail_content = RunnableLambda(choose_week) | parser
#================


def generate_mailto_link(final_mail):
    """
    Mailto-safe implementation:
    - ONE email in To
    - CC supported (mentor)
    - Remaining guessed emails in BCC
    """

    to_email = final_mail["to"][0]

    cc_emails = final_mail.get("cc", [])
    cc_field = ",".join(cc_emails)

    bcc_emails = final_mail.get("bcc", [])
    bcc_field = ",".join(bcc_emails)

    params = {
        "subject": final_mail["subject"],
        "body": final_mail["content"],
    }

    if cc_field:
        params["cc"] = cc_field

    if bcc_field:
        params["bcc"] = bcc_field

    query = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    return f"mailto:{to_email}?{query}"

@app.get("/")
def read_root():
    return {"message": "Outreach Automation API is running"}

@app.post("/api/generate-email", response_model=EmailResponse)
async def generate_email(request: EmailRequest):
    try:
        # Get employee info
        info = get_employee_info(request.fullName, request.companyName)
        
        id_guesses = {
            'first': info["first"],
            'last': info["last"],
            'company_domain': info["company_domain"],
            'company': info['company'],
            'week': request.week
        }

        # Initialize parsers and model
#         parser = StrOutputParser()
#         parserjson = JsonOutputParser()
#         base_llm = HuggingFacePipeline.from_model_id(
#     model_id=model_id,
#     task="text-generation",
#     pipeline_kwargs={
#         "max_new_tokens": 120,
#         # "temperature": 0.7,
#         "do_sample": False
#     },
#     model_kwargs={
#         "torch_dtype": "auto",
#         "device_map": "auto"
#     }
# )
#         model = ChatHuggingFace(llm=base_llm)

        # Generate email guesses
        # chain_to_find_possible_ids = EMAIL_PROMPT | model | parserjson
        result1 = chain_to_find_possible_ids.invoke(id_guesses)
        email_guesses = result1.get("email_guesses", [])

        # Generate email content
        # chain_to_give_mail_content = RunnableLambda(choose_week) | parser
        result2 = chain_to_give_mail_content.invoke(id_guesses)

        # Rank email guesses by confidence
        first_name = info["first"]
        last_name = info["last"]

        ranked_emails = sorted(
            email_guesses,
            key=lambda e: score_email(e, first_name, last_name),
            reverse=True
        )

        # Mailto-safe selection
        to_who = ranked_emails[:1]       # best guess
        bcc_who = ranked_emails[1:10]     # next best (cap to keep mailto short)

        # Short mailto-safe body
        MAILTO_BODY = """Dear Mentee,
Detailed outreach draft copied to your clipboard. Kindly paste it here
Regards, Ish
"""

        final_mail = {
            "to": to_who,
            "cc": [request.mentorId] if request.mentorId else [],
            "bcc": bcc_who,
            "subject": "Greetings of the day from Manipal Institute of Technology (MIT), Bengaluru!",
            "content": MAILTO_BODY,
        }

        mailto_link = generate_mailto_link(final_mail)

        return EmailResponse(
            emailContent=result2,
            mailtoLink=mailto_link,
            emailGuesses=ranked_emails,
            success=True,
            message="Email generated successfully"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating email: {str(e)}")

class DraftMailRequest(BaseModel):
    name: str
    company: str
    mentor_id: str
    week: str

@app.post("/draft-mail", response_model=EmailResponse)
async def draft_mail_compat(req: DraftMailRequest):
    mapped = EmailRequest(
        fullName=req.name,
        companyName=req.company,
        mentorId=req.mentor_id,
        week=req.week,
    )
    return await generate_email(mapped)
