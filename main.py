# mount_crm

import time
import csv
import smtplib
from email.mime.text import MIMEText
import os

contacts_existed_before_run = os.path.exists("contacts.csv")
followup1_existed_before_run = os.path.exists("followup1.csv")
followup2_existed_before_run = os.path.exists("followup2.csv")
followup3_existed_before_run = os.path.exists("followup3.csv")
followup4_existed_before_run = os.path.exists("followup4.csv")
followup5_existed_before_run = os.path.exists("followup5.csv")


def rename_all_files_bottom_up():
    if os.path.exists("followup5.csv"):
        add_to_laterprospects()
    else:
        print("No followup5.csv to archive before renaming.")

    if os.path.exists("followup4.csv"):
        if os.path.exists("followup5.csv"):
            print("❌ followup5.csv already exists. Rename stopped to avoid overwriting it.")
            return False

        os.rename("followup4.csv", "followup5.csv")
        print("✅ followup4.csv renamed to followup5.csv")

    if os.path.exists("followup3.csv"):
        if os.path.exists("followup4.csv"):
            print("❌ followup4.csv already exists. Rename stopped to avoid overwriting it.")
            return False

        os.rename("followup3.csv", "followup4.csv")
        print("✅ followup3.csv renamed to followup4.csv")

    if os.path.exists("followup2.csv"):
        if os.path.exists("followup3.csv"):
            print("❌ followup3.csv already exists. Rename stopped to avoid overwriting it.")
            return False

        os.rename("followup2.csv", "followup3.csv")
        print("✅ followup2.csv renamed to followup3.csv")

    if os.path.exists("followup1.csv"):
        if os.path.exists("followup2.csv"):
            print("❌ followup2.csv already exists. Rename stopped to avoid overwriting it.")
            return False

        os.rename("followup1.csv", "followup2.csv")
        print("✅ followup1.csv renamed to followup2.csv")

    if os.path.exists("contacts.csv"):
        if os.path.exists("followup1.csv"):
            print("❌ followup1.csv already exists. Rename stopped to avoid overwriting it.")
            return False

        os.rename("contacts.csv", "followup1.csv")
        print("✅ contacts.csv renamed to followup1.csv")
    else:
        print("contacts.csv does not exist. Skipping contacts.csv rename.")

    return True


def add_to_laterprospects():
    if os.path.exists("followup5.csv"):
        print("Follow Up 5 exists. Adding to laterprospects.csv")
        with open("followup5.csv", "r", newline='', encoding='utf-8-sig') as file:
            reader = csv.DictReader(file)
            laterprospects_exists = os.path.exists("laterprospects.csv")
            with open("laterprospects.csv", "a", newline='', encoding='utf-8-sig') as later_file:
                fieldnames = ["firstname", "name", "email", "location"]
                writer = csv.DictWriter(later_file, fieldnames=fieldnames)
                if not laterprospects_exists:
                    writer.writeheader()
                for row in reader:
                    writer.writerow(row)
        os.remove("followup5.csv")
        return True
    else:
        print("Follow up 5 does not exist.")
        return False


# Your email credentials
EMAIL = "mountstudioservices@gmail.com"
PASSWORD = "hxdg iixk jknk cxsq"


# Email sending function
def send_email(to_email, subject, template):
    time.sleep(5)
    msg = MIMEText(template)
    msg['Subject'] = subject
    msg['From'] = EMAIL
    msg['To'] = to_email

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)
        print(f"✅ Sent to {to_email}")


# EMAIL OUTREACH FLOW
all_sent = True

if contacts_existed_before_run:
    with open('contacts.csv', newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)

        for row in reader:
            firstname = row['firstname']
            name = row['name']
            email = row['email'].strip()
            location = row['location']

            if not email or not firstname or not name:
                print(f"⚠️  Skipping invalid row: {name} - missing email or data")
                all_sent = False
                continue

            subject = f""" Quick idea for {name}'s enrollment ads'"""
            template = f"""Hi {firstname},

We have yet to be properly introduced, I’m Marvin. I came across {name} and liked how your program is positioned for professionals looking to build workforce-ready tech skills.

As a tech student, I see a lot of people around me looking at certificates to strengthen their resumes, especially with how competitive tech roles have become.

I started Mount Market Services to help online education programs turn that kind of interest into actual inquiries and enrollments. The way we approach it is pretty simple: we look at what people are already responding to, where interest is dropping off, and which ad angles are most likely to move someone from “interested” to “ready to inquire.”

I’d be happy to put together 2 free ad concepts for {name}: one reel-style creative and one retargeting post to give you insight to how your program could present online.

Would you be open to me sending those over?

Thanks,
Marvin

Marvin Tientcheu
Managing Director, Mount Market Services LLC, {location}
Data Science & Quantitative Economics Student - Loyola University Maryland
📞 (240) 447-3447
"""

            try:
                send_email(email, subject, template)
            except Exception as e:
                all_sent = False
                print(f"❌ Failed to send to {email}: {str(e)}")
                continue

    if all_sent:
        print("Completed sending all emails.")
        time.sleep(60)
    else:
        print("⚠️ Some emails failed or rows were invalid. contacts.csv was NOT renamed.")
else:
    print("contacts.csv does not exist. Skipping regular outreach emails.")

# FIRST EMAIL FOLLOW UP FLOW
all_sent2 = True

if followup1_existed_before_run:
    with open("followup1.csv", newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for row in reader:
            firstname = row['firstname']
            name = row['name']
            email = row['email'].strip()

            if not email or not firstname or not name:
                print(f"⚠️  Skipping invalid row: {name} - missing email or data")
                all_sent2 = False
                continue

            location = row['location']
            subject = f""" New Enrollments in the {location} area + Use these 2 Instagram creatives to attract them """
            template = f"""Hi {firstname}.

Sorry we missed you! I know things get busy... so lets reiterate.

I'm Marvin, the founder of MMS. The opportunity we’re presenting you with is simple: using statistical analysis, industry-relevant KPIs, and your existing enrollment acquisition funnel to help turn more traffic on {name}'s social media into enrollments in your program, while saving your growth team time on manual performance review. Or in other words: Use data, statistics and software to make your customer acquisition more efficient and save time for your team.

Now, I’m not the salesman type... and this might not be the best outreach email ever, however I believe showing is more valuable than telling.

I’d still be happy to create 2 free custom content samples for {name}: one ad-style creative designed to capture interest from students and recent grads, and one informational social post that presents your program clearly online.

Would you be open to viewing these samples?

Best,
Marvin Tientcheu
Managing Director, Mount Market Services LLC, {location}
Data Science & Quantitative Economics Student - Loyola University Maryland
📞 (240) 447-3447
"""

            try:
                send_email(email, subject, template)
            except Exception as e:
                all_sent2 = False
                print(f"❌ Failed to send to {email}: {str(e)}")
                continue

    if all_sent2:
        print("Completed sending all follow up 1 emails.")
        time.sleep(60)
    else:
        print("⚠️ Some emails failed or rows were invalid. followup1.csv was NOT renamed.")
else:
    print("followup1.csv does not exist. Skipping follow up 1 emails.")

# SECOND EMAIL FOLLOW UP FLOW
all_sent3 = True

if followup2_existed_before_run:
    with open("followup2.csv", newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for row in reader:
            firstname = row['firstname']
            name = row['name']
            email = row['email'].strip()

            if not email or not firstname or not name:
                print(f"⚠️  Skipping invalid row: {name} - missing email or data")
                all_sent3 = False
                continue

            location = row['location']
            subject = f"""Professionals in {location} are looking for tech certifications + 2 {name} Instagram creatives to attract them"""
            template = f"""Hello {firstname}

We have yet to be properly introduced, I'm Marvin and I like how your program is positioned for professionals looking to build workforce-ready, tech skills. As a student myself, I often see my classmates turning to online certificates in order to boost their resumes in a competitive tech job market.

That’s why I’m reaching out. I’m a Data Science & Economics student who started MMS last year to help online education programs turn public-facing content into more qualified inquiries and enrollment interest.

You likely already have your own top-funnel digital advertising system, hence why my team's approach is more technical than simply posting content and standard digital advertising. Here’s what we do: We look at the performance signals behind an enrollment campaign: creative engagement, cost per inquiry, audience drop-off, and where spend has failed to convert. From there, we use w analysis to identify which content angles are actually producing student interest and where small adjustments could improve lead quality, which saves your team time on management.

Now, I know I'm not quite the salesman... hence why I believe showing is more valuable than telling.

I’d love to design 2 free, custom, reel samples for you (one ad-style creative + one social post) so you can see how {name} could present itself online. Would you be open to receiving these samples?

Thanks,
Marvin

Marvin Tientcheu
Managing Director, Mount Market Services LLC, {location}
Data Science & Quantitative Economics Student - Loyola University Maryland
📞 (240) 447-3447
"""
            try:
                send_email(email, subject, template)
            except Exception as e:
                all_sent3 = False
                print(f"❌ Failed to send to {email}: {str(e)}")
                continue

    if all_sent3:
        print("Completed sending all follow up 2 emails.")
        time.sleep(60)
    else:
        print("⚠️ Some emails failed or rows were invalid. followup2.csv was NOT renamed.")
else:
    print("followup2.csv does not exist. Skipping follow up 2 emails.")

# THIRD EMAIL FOLLOW UP FLOW
all_sent4 = True

if followup3_existed_before_run:
    with open("followup3.csv", newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for row in reader:
            firstname = row['firstname']
            name = row['name']
            email = row['email'].strip()

            if not email or not firstname or not name:
                print(f"⚠️  Skipping invalid row: {name} - missing email or data")
                all_sent4 = False
                continue

            location = row['location']
            subject = f"""{name}, Attract professionals in {location} with These 2 Instagram creatives """
            template = f"""Hi {firstname},

You might be the wrong person, but is there anybody in your company that we should be reaching out to about this? I'd love to connect with the riht person and explore how we can assist your team in data-driven enrollment acquisition.

Best,
Marvin

Marvin Tientcheu
Managing Director, Mount Market Services LLC, {location}
Data Science & Quantitative Economics Student - Loyola University Maryland
📞 (240) 447-3447
"""

            try:
                send_email(email, subject, template)
            except Exception as e:
                all_sent4 = False
                print(f"❌ Failed to send to {email}: {str(e)}")
                continue

    if all_sent4:
        print("Completed sending all follow up 3 emails.")
        time.sleep(60)
    else:
        print("⚠️ Some emails failed or rows were invalid. followup3.csv was NOT renamed.")
else:
    print("followup3.csv does not exist. Skipping follow up 3 emails.")

# FOURTH EMAIL FOLLOW UP FLOW
all_sent5 = True

if followup4_existed_before_run:
    with open("followup4.csv", newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for row in reader:
            firstname = row['firstname']
            name = row['name']
            email = row['email'].strip()

            if not email or not firstname or not name:
                print(f"⚠️  Skipping invalid row: {name} - missing email or data")
                all_sent5 = False
                continue

            location = row['location']
            subject = f""""Still Open to 2 Instagram Content Samples for {name}? 🎓"""
            template = f""" Hi {firstname}

Hope all is well with you and your team at {name}.

I know this may not be a priority right now, but I wanted to follow up because more education programs are moving toward short-form Instagram and META, top-funnel content to reach students, recent grads, and early-career professionals before they commit to a program.

The main idea is simple: make {name} easier to understand online, show the value of your program clearly, and create top-funnel content that can turn student attention into real enrollment inquiries.

I’d still be happy to create 2 free custom content samples for {name}: one ad-style creative and one informational post you could use as a starting point.

Would you be open to receiving these samples?

Best,
Marvin Tientcheu
Managing Director, Mount Market Services LLC, {location}
Data Science & Quantitative Economics Student - Loyola University Maryland
📞 (240) 447-3447"""

            try:
                send_email(email, subject, template)
            except Exception as e:
                all_sent5 = False
                print(f"❌ Failed to send to {email}: {str(e)}")
                continue

    if all_sent5:
        print("Completed sending all follow up 4 emails.")
        time.sleep(60)
    else:
        print("⚠️ Some emails failed or rows were invalid. followup4.csv was NOT renamed.")
else:
    print("followup4.csv does not exist. Skipping follow up 4 emails.")

# FIFTH EMAIL FOLLOW UP FLOW
all_sent6 = True

if followup5_existed_before_run:
    with open("followup5.csv", newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for row in reader:
            firstname = row['firstname']
            name = row['name']
            email = row['email'].strip()

            if not email or not firstname or not name:
                print(f"⚠️  Skipping invalid row: {name} - missing email or data")
                all_sent6 = False
                continue

            location = row['location']
            subject = f"""Final Follow-Up: 2 Program Enrollment Content Samples for {name} 🎓"""
            template = f"""Hi {firstname},

Just wanted to send one final follow-up here.

One thing I’ve noticed from the student side is that students and recent grads usually start looking into tech certificates before they fully know which program they trust. A lot of that attention is happening on Instagram and META, especially around resume-building, career skills, and workforce-ready training.

If {name} is not showing up clearly in that space, there may be students who would be interested but never get a strong first impression of the program.

The offer is still simple: I’d be happy to create 2 free custom content samples for {name}: one ad-style creative and one informational post built for a student/post-grad audience.

Would you be open to me sending those over?

Best,
Marvin Tientcheu
Managing Director, Mount Market Services LLC, {location}
Data Science & Quantitative Economics Student - Loyola University Maryland
📞 (240) 447-3447"""

            try:
                send_email(email, subject, template)
            except Exception as e:
                all_sent6 = False
                print(f"❌ Failed to send to {email}: {str(e)}")
                continue

    if all_sent6:
        print("Completed sending all follow up 5 emails.")
    else:
        print("⚠️ Some emails failed or rows were invalid. followup5.csv was not renamed.")

print("✅ Email sending phase finished. Starting bottom-up renaming regardless of invalid/skipped emails.")
rename_all_files_bottom_up()