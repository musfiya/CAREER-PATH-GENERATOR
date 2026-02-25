import random
import time
intrests= { 
    "technology":["cybersecurity analyst","software developer","AI-ML engineer","data scientist"],
    "business":["entreprenuer","business analyst","marketing manager"],
    "health":["doctor","nurse","physician","nutrionist","psychologist"],
    "arts":["journalist","film maker","writer","graphic designer"]
}
skills={
    "analytical":["data scientist","data analyst","research analyst"],
    "creative":["writer","content creator","UI/UX designer"],
    "communication":["HR manager","public relations specialist"],
    "problem solving":["engineer","consultant"]
}
work_styles={
    "independent":["freelancer","consultant"],
    "teams":["project manager","team leader"],
    "remote":["online teacher","remote developer"],
    "field":["civil engineer","journalist"]
}
print("="*50)
print("AVAILABLE OPTIONS")
print("="*50)
print("INTRESTS:")
for i,item in enumerate(intrests,1):
    print(f"{i} . {item} ")
print("SKILLS")
for i,item in enumerate(skills,1):
    print(f"{i} . {item} ")
print("WORK STYLES:")
for i,item in enumerate(work_styles,1):
    print(f"{i} . {item} ")
while True:

    print("enter your prefernences ( or type exit to quit)")
    intrest=input("enter your intrests ").strip().lower()
    if intrest=="exit":
        break
    skill=input("enter your skills ").strip().lower()
    style=input("enter your workk style ").strip().lower()
    career_options=[]
    if intrest in intrests:
        career_options.extend(intrests[intrest])
    if skill in skills:
        career_options.extend(skills[skill])
    if style in work_styles:
        career_options.extend(work_styles[style])
    print("="*50)
    print("CARRER PATH GENERATOR")
    print("="*50)
    time.sleep(3)
    if career_options:
        career=random.choice(career_options)
        print("="*50)
        print(f"suggested carrer:{career}")
        print("="*50)
        if intrest in intrests:
            print(f"matches your intrests in {intrest.title()}")
        if skill in skills:
            print(f"uses your {skill} skills")
        if style in work_styles:
            print(f"fits your {style} work style")
    else:
        print("no matching career found . try different inputs")
        again=input("generate another recommendation(y/n)").strip().lower()
        if again!="y":
            break
