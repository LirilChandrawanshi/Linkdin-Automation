'''
Author:     Liril Chandrawanshi
LinkedIn:   https://www.linkedin.com/in/liril-chandrawanshi-a087aa1aa/
GitHub:     https://github.com/LirilChandrawanshi
'''


###################################################### APPLICATION INPUTS ######################################################


# >>>>>>>>>>> Easy Apply Questions & Inputs <<<<<<<<<<<

# Give an relative path of your default resume to be uploaded. If file in not found, will continue using your previously uploaded resume in LinkedIn.
default_resume_path = "all resumes/default/liril-chandrawanshi.pdf"      # (In Development)

# What do you want to answer for questions that ask about years of experience you have, this is different from current_experience? 
years_of_experience = "2"          # A number in quotes Eg: "0","1","2","3","4", etc.

# Do you need visa sponsorship now or in future?
require_visa = "No"               # "Yes" or "No"

# What is the link to your portfolio website, leave it empty as "", if you want to leave this question unanswered
website = "https://github.com/LirilChandrawanshi"                        # "www.example.bio" or "" and so on....

# Please provide the link to your LinkedIn profile.
linkedIn = "https://www.linkedin.com/in/liril-chandrawanshi-a087aa1aa/"       # "https://www.linkedin.com/in/example" or "" and so on...

# What is the status of your citizenship? # If left empty as "", tool will not answer the question. However, note that some companies make it compulsory to be answered
# Valid options are: "U.S. Citizen/Permanent Resident", "Non-citizen allowed to work for any employer", "Non-citizen allowed to work for current employer", "Non-citizen seeking work authorization", "Canadian Citizen/Permanent Resident" or "Other"
us_citizenship = "Other"



## SOME ANNOYING QUESTIONS BY COMPANIES 🫠 ##

# What to enter in your desired salary question (American and European), What is your expected CTC (South Asian and others)?, only enter in numbers as some companies only allow numbers,
desired_salary = 0          # 80000, 90000, 100000 or 120000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your expected CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
And if asked in months, then it will divide by 12 and answer. Examples:
* 2400000 will be answered as "200000"
* 850000 will be answered as "70833"
'''

# What is your current CTC? Some companies make it compulsory to be answered in numbers...
current_ctc = 0            # 800000, 900000, 1000000 or 1200000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your current CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
# And if asked in months, then it will divide by 12 and answer. Examples:
# * 2400000 will be answered as "200000"
# * 850000 will be answered as "70833"
'''

# (In Development) # Currency of salaries you mentioned. Companies that allow string inputs will add this tag to the end of numbers. Eg: 
# currency = "INR"                 # "USD", "INR", "EUR", etc.

# What is your notice period in days?
notice_period = 0                   # Any number >= 0 without quotes. Eg: 0, 7, 15, 30, 45, etc.
'''
Note: If question has 'month' or 'week' in it (Example: What is your notice period in months), 
then it will divide by 30 or 7 and answer respectively. Examples:
* For notice_period = 66:
  - "66" OR "2" if asked in months OR "9" if asked in weeks
* For notice_period = 15:"
  - "15" OR "0" if asked in months OR "2" if asked in weeks
* For notice_period = 0:
  - "0" OR "0" if asked in months OR "0" if asked in weeks
'''

# Your LinkedIn headline in quotes Eg: "Software Engineer @ Google, Masters in Computer Science", "Recent Grad Student @ MIT, Computer Science"
linkedin_headline = "Software Engineer @ Univest | Full-Stack Developer | React.js, Next.js, Spring Boot, Java | Serving 7M+ Users" # "Headline" or "" to leave this question unanswered

# Your summary in quotes, use \n to add line breaks if using single quotes "Summary".You can skip \n if using triple quotes """Summary"""
linkedin_summary = """
Full-stack Software Engineer at Univest building high-traffic fintech apps with React.js, Next.js, TypeScript, Spring Boot, and Java in Agile, serving 7M+ users. From UI redesigns driving 190% traffic growth to backend systems powering real-time trading platforms. MCA from BIT Mesra. Solved 400+ problems on LeetCode and GeeksforGeeks. Passionate about building scalable, high-impact products.
"""

'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Your cover letter in quotes, use \n to add line breaks if using single quotes "Cover Letter".You can skip \n if using triple quotes """Cover Letter""" (This question makes sense though)
cover_letter = """
Dear Hiring Manager,

I am writing to express my interest in the open position at your organization. I am a Full-stack Software Engineer currently at Univest, where I build high-traffic fintech applications serving 7M+ users using React.js, Next.js, TypeScript, Spring Boot, and Java.

At Univest, I shipped subscription-based brokerage plans for 2M+ daily active users contributing to 20% business growth, redesigned 5+ high-traffic pages driving 190% traffic growth, and built a News CMS with AI-powered content generation that increased article output by 245%. I also implemented platform-wide SEO improvements driving 56% increase in signups and 2.3x growth in M0 revenue.

Previously at Monkhub Innovations, I engineered scalable RESTful APIs with Java and Spring Boot, improving API response time by 25% and backend efficiency by 40%.

My technical skills include Java, JavaScript, React.js, Next.js, Spring Boot, Docker, MySQL, MongoDB, PostgreSQL, and GCP. I have solved 400+ problems on LeetCode and GeeksforGeeks.

I would welcome the opportunity to contribute to your team and bring my full-stack expertise to your organization.

Thank you for your consideration.

Sincerely,
Liril Chandrawanshi
"""
# Your user_information_all letter in quotes, use \n to add line breaks if using single quotes "user_information_all".You can skip \n if using triple quotes """user_information_all""" (This question makes sense though)
# We use this to pass to AI to generate answer from information , Assuing Information contians eg: resume  all the information like name, experience, skills, Country, any illness etc. 
user_information_all ="""
Name: Liril Chandrawanshi
Location: Gurgaon, India
Phone: +91 8800857706
Email: myselfliril@gmail.com

Education:
- Master of Computer Applications (MCA), Birla Institute of Technology, Mesra, Ranchi (Aug 2023 - Aug 2025), CGPA: 7.83
- Bachelor of Computer Science (B.Sc.), Government Motilal Vigyan Mahavidyalaya, Bhopal (Aug 2019 - May 2022), Percentage: 74.73%

Experience:
1. Univest - Software Engineer (Jul 2025 - Present, Gurgaon, India)
   - Built subscription-based brokerage plans system (V1 + V2) using Next.js SSR for 2M+ daily active users, contributing to 20% business growth
   - Redesigned 5+ high-traffic product pages driving 190% traffic growth
   - Developed full-stack Mutual Funds Premium page with Spring Boot CMS backend and platform APIs
   - Built News CMS with Spring Boot and AI-powered content generation, increased article output by 245%
   - Implemented platform-wide SEO improvements driving 56% increase in signups and 2.3x growth in M0 revenue
   - Deployed and managed production apps on GCP via SSH, PM2, and Supervisord

2. Monkhub Innovations - Java Developer Intern (Apr 2025 - Jul 2025, Gurgaon, India)
   - Engineered scalable RESTful APIs with Java and Spring Boot, improved response time by 25%
   - Optimized API performance by refactoring GET to POST endpoints, improving efficiency by 40%
   - Collaborated with a team of 3 developers on microservices architecture

Projects:
1. OpenTalk - Real-time chat application (Java, Spring Boot, Next.js, Tailwind, Docker, MongoDB, WebSockets)
2. Smart Resume Genie - AI-powered resume builder (Java, Spring Boot, Next.js, Tailwind, MongoDB, OpenAI APIs)

Technical Skills:
- Languages: Java, JavaScript, SQL, HTML/CSS, DSA
- Frontend: React.js, Next.js, Redux, Tailwind CSS
- Backend: Spring Boot, REST APIs, WebSockets, MySQL, MongoDB, PostgreSQL
- Tools: Git, GitHub, Docker, CI/CD, GCP, PM2, Nginx, SSH, Jira, Vercel, JUnit, Postman, Agile/Scrum
- Analytics: Mixpanel, CleverTap, Google Analytics
- Problem Solving: 400+ problems on LeetCode and GeeksforGeeks, 5 stars Java & Problem Solving on HackerRank
"""
'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Name of your most recent employer
recent_employer = "Univest" # "", "Lala Company", "Google", "Snowflake", "Databricks"

# Example question: "On a scale of 1-10 how much experience do you have building web or mobile applications? 1 being very little or only in school, 10 being that you have built and launched applications to real users"
confidence_level = "8"             # Any number between "1" to "10" including 1 and 10, put it in quotes ""
##



# >>>>>>>>>>> RELATED SETTINGS <<<<<<<<<<<

## Allow Manual Inputs
# Should the tool pause before every submit application during easy apply to let you check the information?
pause_before_submit = True         # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''

# Should the tool pause if it needs help in answering questions during easy apply?
# Note: If set as False will answer randomly...
pause_at_failed_question = True    # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''
##

# Do you want to overwrite previous answers?
overwrite_previous_answers = False # True or False, Note: True or False are case-sensitive







