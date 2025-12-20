from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate


def choose_week(x):
    first=x['first']
    last=x['last']
    company=x['company']
    week=int(input('enter week:    '))
    if week == int(1):
        prompt=PromptTemplate.from_template("""Dear {first} {last} ,
Greetings of the day from Manipal Institute of Technology (MIT), Bengaluru!
Hope you are doing well.
We are pleased to introduce you to the Manipal Academy of Higher Education, Bengaluru
(MAHE B'LRU), a prestigious campus established in 2021. In just a few years, we have
established ourselves as a key educational hub in the vibrant city of Bengaluru, offering a
diverse and contemporary range of programs.
At the forefront of our offerings is the Manipal Institute of Technology (MIT), Bengaluru,
which is dedicated to nurturing future leaders who are digitally savvy, analytically strong,
and socially responsible. As part of our vision, we are committed to building and
maintaining mutually beneficial relationships with the industry through our Campus
Connect Program.
We would like to invite you to be a part of our Campus Connect Program in terms of the
following:
· Guest Lectures
· Live Projects
· Summer Internships
· Final Placement
· Competitions
Here’s a brief about our campus, its achievements, and the programs offered:
· It is a flagship campus, an Institution of Eminence, located in the heart of Bengaluru.
· It is accredited with A++ grade by NAAC.
· It is ranked 4th in India according to the National Institutional Ranking Framework (NIRF)
2024.
· It is ranked 2nd in India’s Best Private Multidisciplinary Universities 2024, according to
Education World.
· It is ranked 1st in India’s Top Deemed Multidisciplinary University 2024 by Careers360,
Outlook, and THEWEEK.
For more information about our campus, please visit MAHE Bengaluru’s Website.
We would be honoured to discuss the Campus Connect Program further and explore how
we can collaborate.Kindly confirm your availability for a brief 15-minute meeting, and we
will gladly schedule it at your convenience.
We look forward to strengthening our partnership with {company} and welcoming you during our
Placement Season this year."""
            
        )

    elif week==int(3):
         prompt=PromptTemplate.from_template("""Dear {first} {last},
I hope this email finds you well. Following up on my previous emails, I wanted to reiterate
our invitation to collaborate with Manipal Institute of Technology (MIT), Bengaluru, through
our Campus Connect Program.
As shared earlier, the program includes opportunities for guest lectures, live projects,
internships, placements, and competitions. With MIT Bengaluru’s strong focus on fostering
industry-ready professionals, we believe this partnership could be mutually beneficial.
Please let me know a convenient time for a brief 15-minute discussion, and we’d be happy
to schedule it accordingly.
Looking forward to your response.""" )
         
    else:
         prompt=PromptTemplate.from_template("""Dear {first} {last},
Greetings from Manipal Institute of Technology (MIT), Bengaluru!
I hope this email finds you well. I am writing to follow up on my earlier email regarding the
Campus Connect Program at Manipal Institute of Technology (MIT), Bengaluru.
We are excited about the opportunity to collaborate and explore mutually beneficial
engagements such as guest lectures, live projects, summer internships, final placements,
and competitions.
As a quick recap:
· MAHE Bengaluru is an Institution of Eminence and a leading multidisciplinary
university in India, consistently ranked among the top private universities by NIRF,
Education World, and Careers360.
· MIT Bengaluru, as a flagship institute of MAHE, strives to build impactful industry
collaborations through programs like guest lectures, internships, live projects, and
placements.
We would love the opportunity to connect for a brief 15-minute meeting to discuss
potential synergies and ways to collaborate under the Campus Connect Program. Kindly
share your availability, and we will schedule the meeting at your convenience.
Looking forward to your response.""" )

    
    # prompt=prompt.invoke({'first':'ishita khanikar', 'last':'khanikar', 'company':'google'})

    return prompt.format(first=first, last=last, company=company)








    
    

    
    

