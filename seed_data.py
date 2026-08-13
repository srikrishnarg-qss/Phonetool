import frappe
import random
from datetime import date, timedelta

frappe.init(site="local.test", sites_path="sites")
frappe.connect()

print("--- Starting Data Seeding for PhoneTool ---")

# 1. Company
company_name = "Quanticus Tech"
if not frappe.db.exists("Company", company_name):
    company = frappe.new_doc("Company")
    company.company_name = company_name
    company.default_currency = "USD"
    company.country = "United States"
    company.insert(ignore_permissions=True)
    print(f"Created Company: {company_name}")

# 2. Office Locations
locations_data = [
    {"name": "Seattle HQ", "city": "Seattle", "country": "United States", "tz": "America/Los_Angeles", "floors": 6},
    {"name": "New York Hub", "city": "New York", "country": "United States", "tz": "America/New_York", "floors": 12},
    {"name": "London Office", "city": "London", "country": "United Kingdom", "tz": "Europe/London", "floors": 4},
    {"name": "Bengaluru Tech Center", "city": "Bengaluru", "country": "India", "tz": "Asia/Kolkata", "floors": 8},
    {"name": "Tokyo Innovation Lab", "city": "Tokyo", "country": "Japan", "tz": "Asia/Tokyo", "floors": 5},
]

for loc in locations_data:
    if not frappe.db.exists("Office Location", loc["name"]):
        doc = frappe.new_doc("Office Location")
        doc.location_name = loc["name"]
        doc.city = loc["city"]
        doc.country = loc["country"]
        doc.timezone = loc["tz"]
        doc.total_floors = loc["floors"]
        doc.insert(ignore_permissions=True)
        print(f"Created Office Location: {loc['name']}")

# 3. Departments
departments = [
    "Executive",
    "Engineering",
    "Product & Design",
    "Sales & Marketing",
    "Human Resources",
    "Finance & Operations"
]

dept_map = {}
for d in departments:
    existing = frappe.db.get_value("Department", {"department_name": d}, "name")
    if not existing:
        try:
            doc = frappe.new_doc("Department")
            doc.department_name = d
            doc.company = company_name
            doc.insert(ignore_permissions=True)
            dept_map[d] = doc.name
            print(f"Created Department: {d} ({doc.name})")
        except Exception:
            dept_map[d] = frappe.db.get_value("Department", {"department_name": d}, "name") or d
    else:
        dept_map[d] = existing

# 4. Designations
designations = [
    "Chief Executive Officer", "Chief Technology Officer", "VP of Product", "VP of Sales", "Head of HR",
    "Engineering Manager", "Staff Software Engineer", "Senior Frontend Engineer", "Backend Developer",
    "DevOps Specialist", "AI/ML Scientist", "Product Manager", "Lead UX Designer", "Account Executive",
    "Marketing Specialist", "People Ops Manager", "Financial Analyst", "Operations Lead"
]

for des in designations:
    if not frappe.db.exists("Designation", des):
        doc = frappe.new_doc("Designation")
        doc.designation_name = des
        doc.insert(ignore_permissions=True)

# Avatar image pool (Unsplash professional avatars)
avatars = [
    "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=400&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=400&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=400&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=400&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=400&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1580489944761-15a19d654956?w=400&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=400&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1560250097-0b93528c311a?w=400&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=400&auto=format&fit=crop&q=80",
]

skills_pool = [
    ("Python", "Expert"), ("Vue.js", "Expert"), ("Frappe Framework", "Expert"),
    ("System Architecture", "Advanced"), ("Machine Learning", "Advanced"), ("React", "Advanced"),
    ("Node.js", "Advanced"), ("Docker & Kubernetes", "Expert"), ("PostgreSQL", "Intermediate"),
    ("UI/UX Design", "Expert"), ("Product Strategy", "Expert"), ("Agile Development", "Advanced"),
    ("AWS & Cloud Infrastructure", "Expert"), ("Data Analytics", "Intermediate"), ("GraphQL", "Intermediate")
]

bios = [
    "Passionate about building scalable distributed systems and empowering engineering teams.",
    "Driven by user-centric design principles and creating delight through polished user interfaces.",
    "Specializing in cloud infrastructure, site reliability engineering, and automated CI/CD pipelines.",
    "Focused on enterprise growth, strategic partnerships, and customer success worldwide.",
    "Dedicated to fostering a diverse, inclusive, and high-performing workplace culture.",
    "Pioneering AI applications and machine learning models to solve complex real-world challenges."
]

fun_facts = [
    "Has completed 5 marathons across 3 continents.",
    "Avid espresso enthusiast and amateur latte artist.",
    "Bakes sourdough bread on weekends and collects vintage vinyl records.",
    "Plays classical piano and speaks four languages fluently.",
    "Built a custom mechanical keyboard from scratch.",
    "Loves high-altitude trekking and photography."
]

raw_employees = [
    ("E001", "Alex Vance", "Male", "Executive", "Chief Executive Officer", None, "Seattle HQ"),
    ("E002", "Elena Rostova", "Female", "Engineering", "Chief Technology Officer", "E001", "Seattle HQ"),
    ("E003", "Marcus Brody", "Male", "Product & Design", "VP of Product", "E001", "New York Hub"),
    ("E004", "Sophia Chen", "Female", "Sales & Marketing", "VP of Sales", "E001", "New York Hub"),
    ("E005", "David Sterling", "Male", "Human Resources", "Head of HR", "E001", "Seattle HQ"),
    
    ("E006", "Vikram Patel", "Male", "Engineering", "Engineering Manager", "E002", "Bengaluru Tech Center"),
    ("E007", "Sarah Jenkins", "Female", "Engineering", "Engineering Manager", "E002", "Seattle HQ"),
    ("E008", "Kenji Sato", "Male", "Engineering", "Staff Software Engineer", "E002", "Tokyo Innovation Lab"),
    ("E009", "Oliver Wright", "Male", "Engineering", "DevOps Specialist", "E002", "London Office"),
    
    ("E010", "Aarav Sharma", "Male", "Engineering", "Senior Frontend Engineer", "E006", "Bengaluru Tech Center"),
    ("E011", "Priya Nair", "Female", "Engineering", "Backend Developer", "E006", "Bengaluru Tech Center"),
    ("E012", "Rohan Mehta", "Male", "Engineering", "Backend Developer", "E006", "Bengaluru Tech Center"),
    ("E013", "Ananya Reddy", "Female", "Engineering", "AI/ML Scientist", "E006", "Bengaluru Tech Center"),
    ("E014", "Liam O'Connor", "Male", "Engineering", "Senior Frontend Engineer", "E007", "Seattle HQ"),
    ("E015", "Emma Watson", "Female", "Engineering", "Backend Developer", "E007", "Seattle HQ"),
    ("E016", "Noah Miller", "Male", "Engineering", "Backend Developer", "E007", "Seattle HQ"),
    ("E017", "Mia Davis", "Female", "Engineering", "DevOps Specialist", "E009", "London Office"),
    ("E018", "Lucas Garcia", "Male", "Engineering", "Senior Frontend Engineer", "E009", "London Office"),
    ("E019", "Yuki Tanaka", "Female", "Engineering", "AI/ML Scientist", "E008", "Tokyo Innovation Lab"),
    ("E020", "Hiroshi Takahashi", "Male", "Engineering", "Backend Developer", "E008", "Tokyo Innovation Lab"),
    
    ("E021", "Chloe Bennet", "Female", "Product & Design", "Lead UX Designer", "E003", "New York Hub"),
    ("E022", "James Wilson", "Male", "Product & Design", "Product Manager", "E003", "New York Hub"),
    ("E023", "Isabella Rossi", "Female", "Product & Design", "Product Manager", "E003", "London Office"),
    ("E024", "Ethan Hunt", "Male", "Product & Design", "Lead UX Designer", "E003", "Seattle HQ"),
    ("E025", "Kavya Iyer", "Female", "Product & Design", "Product Manager", "E003", "Bengaluru Tech Center"),
    
    ("E026", "Daniel Kim", "Male", "Sales & Marketing", "Account Executive", "E004", "New York Hub"),
    ("E027", "Olivia Taylor", "Female", "Sales & Marketing", "Marketing Specialist", "E004", "New York Hub"),
    ("E028", "Benjamin White", "Male", "Sales & Marketing", "Account Executive", "E004", "London Office"),
    ("E029", "Charlotte Green", "Female", "Sales & Marketing", "Marketing Specialist", "E004", "Seattle HQ"),
    ("E030", "Siddharth Rao", "Male", "Sales & Marketing", "Account Executive", "E004", "Bengaluru Tech Center"),
    
    ("E031", "Grace Harris", "Female", "Human Resources", "People Ops Manager", "E005", "Seattle HQ"),
    ("E032", "Henry Martin", "Male", "Human Resources", "People Ops Manager", "E005", "New York Hub"),
    ("E033", "Deepika Padukone", "Female", "Human Resources", "People Ops Manager", "E005", "Bengaluru Tech Center"),
    
    ("E034", "Jack Thompson", "Male", "Finance & Operations", "Financial Analyst", "E001", "New York Hub"),
    ("E035", "Amelia Clark", "Female", "Finance & Operations", "Operations Lead", "E001", "London Office"),
    
    ("E036", "Arjun Gupta", "Male", "Engineering", "Backend Developer", "E006", "Bengaluru Tech Center"),
    ("E037", "Neha Kapoor", "Female", "Engineering", "Senior Frontend Engineer", "E006", "Bengaluru Tech Center"),
    ("E038", "Suresh Kumar", "Male", "Engineering", "DevOps Specialist", "E006", "Bengaluru Tech Center"),
    ("E039", "Emily Adams", "Female", "Engineering", "Backend Developer", "E007", "Seattle HQ"),
    ("E040", "Michael Baker", "Male", "Engineering", "Senior Frontend Engineer", "E007", "Seattle HQ"),
    ("E041", "Jessica Gonzalez", "Female", "Sales & Marketing", "Account Executive", "E004", "New York Hub"),
    ("E042", "William Nelson", "Male", "Sales & Marketing", "Marketing Specialist", "E004", "London Office"),
    ("E043", "Sofia Martinez", "Female", "Product & Design", "Lead UX Designer", "E003", "Tokyo Innovation Lab"),
    ("E044", "Ren Suzuki", "Male", "Engineering", "Senior Frontend Engineer", "E008", "Tokyo Innovation Lab"),
    ("E045", "Aoi Watanabe", "Female", "Engineering", "Backend Developer", "E008", "Tokyo Innovation Lab"),
    ("E046", "Charles King", "Male", "Finance & Operations", "Financial Analyst", "E034", "Seattle HQ"),
    ("E047", "Victoria Scott", "Female", "Human Resources", "People Ops Manager", "E005", "London Office"),
    ("E048", "Karthik Raja", "Male", "Engineering", "AI/ML Scientist", "E006", "Bengaluru Tech Center"),
    ("E049", "Zara Khan", "Female", "Product & Design", "Product Manager", "E003", "Seattle HQ"),
    ("E050", "Leo Dupont", "Male", "Sales & Marketing", "Account Executive", "E004", "London Office"),
]

today = date.today()
emp_id_map = {}

# Pass 1: Create all Employees without reports_to to get their doc names
for idx, (ref_id, name, gender, raw_dept, desig, _, loc) in enumerate(raw_employees):
    dept = dept_map.get(raw_dept, raw_dept)
    
    parts = name.split()
    first_name = parts[0]
    last_name = " ".join(parts[1:]) if len(parts) > 1 else ""

    if idx % 5 == 0:
        dob = today - timedelta(days=365*random.randint(25, 45) + random.randint(-3, 3))
    else:
        dob = today - timedelta(days=365*random.randint(22, 50) + random.randint(10, 300))
        
    if idx % 4 == 0:
        doj = today - timedelta(days=365*random.randint(1, 5) + random.randint(-2, 2))
    else:
        doj = today - timedelta(days=365*random.randint(1, 7) + random.randint(10, 250))

    email_prefix = name.lower().replace(" ", ".").replace("'", "")
    company_email = f"{email_prefix}@quanticustech.com"
    cell_phone = f"+1 (555) {random.randint(100, 999)}-{random.randint(1000, 9999)}"

    existing = frappe.db.get_value("Employee", {"company_email": company_email}, "name")
    if not existing:
        emp = frappe.new_doc("Employee")
        emp.first_name = first_name
        emp.last_name = last_name
        emp.employee_name = name
        emp.gender = gender
        emp.date_of_birth = dob
        emp.date_of_joining = doj
        emp.status = "Active"
        emp.company = company_name
        emp.department = dept
        emp.designation = desig
        emp.company_email = company_email
        emp.cell_phone = cell_phone
        emp.image = avatars[idx % len(avatars)]
        emp.insert(ignore_permissions=True)
        actual_name = emp.name
        print(f"Created Employee [{ref_id} -> {actual_name}]: {name}")
    else:
        actual_name = existing
        emp = frappe.get_doc("Employee", actual_name)
        emp.date_of_birth = dob
        emp.date_of_joining = doj
        emp.save(ignore_permissions=True)
        
    emp_id_map[ref_id] = actual_name

# Pass 2: Set reports_to and create Phonetool Profiles
for idx, (ref_id, name, gender, _, _, ref_reports_to, loc) in enumerate(raw_employees):
    actual_emp_name = emp_id_map[ref_id]
    
    if ref_reports_to and ref_reports_to in emp_id_map:
        reports_to_doc = emp_id_map[ref_reports_to]
        frappe.db.set_value("Employee", actual_emp_name, "reports_to", reports_to_doc)
        
    # Phonetool Profile
    email_prefix = name.lower().replace(" ", ".").replace("'", "")
    if not frappe.db.exists("Phonetool Profile", actual_emp_name):
        prof = frappe.new_doc("Phonetool Profile")
        prof.employee = actual_emp_name
        prof.nickname = name.split()[0]
        prof.pronouns = "He/Him" if gender == "Male" else "She/Her"
        prof.bio = random.choice(bios)
        prof.fun_fact = random.choice(fun_facts)
        prof.slack_handle = f"@{email_prefix}"
        prof.github_handle = email_prefix.replace(".", "")
        prof.linkedin_url = f"https://linkedin.com/in/{email_prefix.replace('.', '')}"
        prof.office_location = loc
        prof.floor = f"Floor {random.randint(1, 4)}"
        prof.desk_number = f"D-{random.randint(101, 499)}"
        
        tz_map = {
            "Seattle HQ": "PST (UTC-8)",
            "New York Hub": "EST (UTC-5)",
            "London Office": "GMT (UTC+0)",
            "Bengaluru Tech Center": "IST (UTC+5:30)",
            "Tokyo Innovation Lab": "JST (UTC+9)"
        }
        prof.timezone = tz_map.get(loc, "UTC")
        
        selected_skills = random.sample(skills_pool, random.randint(2, 4))
        for sk_name, sk_level in selected_skills:
            prof.append("skills", {"skill_name": sk_name, "proficiency": sk_level})
            
        prof.insert(ignore_permissions=True)
        print(f"Created Phonetool Profile for {name} ({actual_emp_name})")

frappe.db.commit()
print("--- Data Seeding Successfully Completed! 50 Employees and Profiles Ready. ---")
