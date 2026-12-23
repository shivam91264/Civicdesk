"""
Seed CivicDesk with reproducible, India-based demonstration data.

Run from the backend directory:
    python seed_data.py
    python seed_data.py --reset
"""

import argparse
import json
import os
import random
import secrets
import uuid
from datetime import date, timedelta

from werkzeug.security import generate_password_hash

from models import (
    db,
    User,
    Department,
    Complaint,
    StatusLog,
    OfficerNote,
    DepartmentApplication,
    ComplaintImages,
    Feedback,
    Notification,
    Assignment,
    ActivityLog,
    TokenBlocklist,
    LoginSession,
    NotificationPreference,
    PasswordResetOTP,
    ContactMessage,
    Announcement,
    now_ist,
)

try:
    from app import app
except ImportError as error:
    raise SystemExit(
        "Could not import `app` from app.py. Run this script from the backend "
        "directory and ensure the Flask app is available there.\n"
        f"Original error: {error}"
    )


DEPARTMENT_SPECS = [
    ("Sanitation Department", "DEPT-SAN", "Solid waste collection and street cleanliness across municipal wards."),
    ("Roads & Infrastructure", "DEPT-ROAD", "Road repairs, footpaths, traffic signs, and public infrastructure."),
    ("Electrical Department", "DEPT-ELEC", "Street lighting and municipal electrical infrastructure."),
    ("Water & Drainage Department", "DEPT-WATER", "Water supply, storm-water drains, and sewer maintenance."),
    ("General Administration", "DEPT-GEN", "Public facilities, civic coordination, and requests outside specialist services."),
]

CATEGORY_DEPARTMENTS = {
    "Garbage Collection": "Sanitation Department",
    "Overflowing Dustbin": "Sanitation Department",
    "Illegal Waste Dumping": "Sanitation Department",
    "Potholes": "Roads & Infrastructure",
    "Road Damage": "Roads & Infrastructure",
    "Public Property Damage": "Roads & Infrastructure",
    "Broken Streetlight": "Electrical Department",
    "Water Leakage": "Water & Drainage Department",
    "Blocked Drainage": "Water & Drainage Department",
    "Other": "General Administration",
}

ISSUES = {
    "Garbage Collection": "Household waste has not been collected on the scheduled route",
    "Overflowing Dustbin": "Community waste bin is overflowing beside the bus stop",
    "Illegal Waste Dumping": "Construction debris has been dumped beside the public garden",
    "Potholes": "Deep pothole is creating a hazard for two-wheelers",
    "Road Damage": "Damaged road surface is obstructing the lane after recent rain",
    "Public Property Damage": "Public park railing is broken near the children's play area",
    "Broken Streetlight": "Streetlight has remained unlit along the residential lane",
    "Water Leakage": "Municipal water pipe is leaking onto the road",
    "Blocked Drainage": "Blocked storm-water drain is causing waterlogging",
    "Other": "Public footpath is obstructed near the local market",
}

PROFILES = [
    ("Aarav Kulkarni", "Male", "Mumbai", "Maharashtra", "400001", "Fort"),
    ("Ananya Deshmukh", "Female", "Mumbai", "Maharashtra", "400053", "Andheri West"),
    ("Rohan Patil", "Male", "Mumbai", "Maharashtra", "400067", "Kandivali West"),
    ("Meera Iyer", "Female", "Mumbai", "Maharashtra", "400076", "Powai"),
    ("Kabir Shaikh", "Male", "Mumbai", "Maharashtra", "400037", "Sewri"),
    ("Isha Nair", "Female", "Mumbai", "Maharashtra", "400050", "Bandra West"),
    ("Vivek Joshi", "Male", "Mumbai", "Maharashtra", "400078", "Bhandup West"),
    ("Sana Khan", "Female", "Mumbai", "Maharashtra", "400022", "Sion"),
    ("Devika Rao", "Female", "Mumbai", "Maharashtra", "400703", "Vashi, Navi Mumbai"),
    ("Manish Gupta", "Male", "Mumbai", "Maharashtra", "400080", "Mulund West"),
    ("Pooja Menon", "Female", "Mumbai", "Maharashtra", "400014", "Dadar East"),
    ("Nikhil Bhosale", "Male", "Mumbai", "Maharashtra", "400064", "Malad West"),
    ("Farah Contractor", "Female", "Mumbai", "Maharashtra", "400005", "Colaba"),
    ("Kunal Chavan", "Male", "Mumbai", "Maharashtra", "400089", "Tilak Nagar"),
    ("Tara Fernandes", "Female", "Mumbai", "Maharashtra", "400026", "Cumballa Hill"),
    ("Siddharth Pillai", "Male", "Mumbai", "Maharashtra", "400097", "Aarey Colony"),
]

WARD_LOCATIONS = [
    ("Ward 1", "Fort", "Shahid Bhagat Singh Road", "opposite the municipal garden"),
    ("Ward 3", "Andheri West", "J P Road", "near the Andheri market"),
    ("Ward 5", "Kandivali West", "M G Road", "beside the community hall"),
    ("Ward 7", "Powai", "Hiranandani Road", "near the bus depot"),
    ("Ward 8", "Sewri", "Rafi Ahmed Kidwai Road", "behind the public school"),
    ("Ward 10", "Bandra West", "Hill Road", "close to the local clinic"),
    ("Ward 12", "Bhandup West", "L B S Marg", "near the railway station"),
    ("Ward 14", "Sion", "Road Number 24", "beside the public library"),
]

COMPLAINT_STATUSES = [
    "Pending",
    "Under Review",
    "Assigned",
    "In Progress",
    "Resolved",
    "Closed",
]
STATUS_CHAIN = ["Pending", "Under Review", "Assigned", "In Progress", "Resolved", "Closed"]
PRIORITIES = ["Low", "Medium", "High", "Emergency"]


def random_past(rng, now, min_days, max_days):
    """Return a reproducible timestamp within the requested past interval."""
    return now - timedelta(
        days=rng.randint(min_days, max_days),
        hours=rng.randint(0, 23),
        minutes=rng.randint(0, 59),
    )


def make_user(
    *,
    name,
    email,
    role,
    status,
    password_hash,
    now,
    rng,
    profile_index,
    department_id=None,
    designation=None,
    created_days_ago=120,
):
    existing = User.query.filter_by(email=email).first()
    if existing:
        return existing

    profile = PROFILES[profile_index % len(PROFILES)]
    first_name = name.split()[0].lower()
    phone = "98{:08d}".format(76501000 + profile_index * 137)
    year = rng.randint(1968, 2002)
    dob = date(year, rng.randint(1, 12), rng.randint(1, 28))
    user = User(
        name=name,
        email=email,
        phone=phone,
        password=password_hash,
        address="{} {}, {}".format(12 + profile_index, profile[5], "Mumbai"),
        city=profile[2],
        state=profile[3],
        pincode=profile[4],
        gender=profile[1],
        dob=dob,
        nationality="Indian",
        emergency_contact="{}'s family - 98{:08d}".format(
            name.split()[-1], 76502000 + profile_index * 113
        ),
        recovery_email="{}.recovery@example.com".format(first_name),
        role=role,
        status=status,
        designation=designation,
        department_id=department_id,
        created_at=random_past(rng, now, created_days_ago, created_days_ago + 90),
    )
    db.session.add(user)
    db.session.flush()
    return user


def reset_db():
    """Delete rows in foreign-key order while leaving the mapped schema intact."""
    for model in (
        OfficerNote,
        DepartmentApplication,
        Notification,
        Feedback,
        Assignment,
        ComplaintImages,
        StatusLog,
        ActivityLog,
        TokenBlocklist,
        LoginSession,
        NotificationPreference,
        PasswordResetOTP,
        ContactMessage,
        Announcement,
        Complaint,
    ):
        db.session.query(model).delete(synchronize_session=False)

    Department.query.update({Department.user_id: None}, synchronize_session=False)
    User.query.update({User.department_id: None}, synchronize_session=False)
    Department.query.delete(synchronize_session=False)
    User.query.delete(synchronize_session=False)

    db.session.commit()
    print("Existing CivicDesk tables reset.")


def seed(seed_value=42):
    if Complaint.query.first():
        print("Complaints already exist; leaving the existing dataset unchanged.")
        print("Run `python seed_data.py --reset` to replace it with the demo dataset.")
        return

    admin_name = os.getenv("ADMIN_NAME")
    admin_email = os.getenv("ADMIN_EMAIL")
    admin_password = os.getenv("ADMIN_PASSWORD")
    seed_password = os.getenv("SEED_DEFAULT_PASSWORD")
    required_settings = {
        "ADMIN_NAME": admin_name,
        "ADMIN_EMAIL": admin_email,
        "ADMIN_PASSWORD": admin_password,
        "SEED_DEFAULT_PASSWORD": seed_password,
    }
    missing_settings = [name for name, value in required_settings.items() if not value]
    if missing_settings:
        raise RuntimeError(
            "Set these environment variables before seeding: {}.".format(
                ", ".join(missing_settings)
            )
        )

    rng = random.Random(seed_value)
    now = now_ist()
    admin_password_hash = generate_password_hash(admin_password)
    seed_password_hash = generate_password_hash(seed_password)
    # Departments are looked up by their public names so the complaint-routing
    # values remain identical to the application's category map.
    departments = {}
    for index, (name, code, description) in enumerate(DEPARTMENT_SPECS):
        department = Department.query.filter_by(department_name=name).first()
        if department is None:
            department = Department(
                department_name=name,
                code=code,
                description=description,
                status="Under Maintenance" if index == 2 else "Active",
                created_at=random_past(rng, now, 300, 900),
            )
            db.session.add(department)
            db.session.flush()
        else:
            department.code = department.code or code
            department.description = department.description or description
        departments[name] = department
    db.session.commit()

    admin = make_user(
        name=admin_name,
        email=admin_email,
        role="Admin",
        status="active",
        password_hash=admin_password_hash,
        now=now,
        rng=rng,
        profile_index=0,
        designation="Municipal Administrator",
        created_days_ago=700,
    )

    officers = {}
    workers = {}
    staff_profiles = [
        ("Rajesh Sawant", "Neha Chavan", "Rajesh Sawant"),
        ("Priyanka More", "Sanjay Jadhav", "Priyanka More"),
        ("Amit Naik", "Kavita Shinde", "Amit Naik"),
        ("Farhan Qureshi", "Suresh Pawar", "Farhan Qureshi"),
        ("Lata Kamble", "Vishal Salvi", "Lata Kamble"),
    ]
    profile_index = 1
    for index, (department_name, _, _) in enumerate(DEPARTMENT_SPECS):
        officer_name, worker_name, _ = staff_profiles[index]
        department_id = departments[department_name].id
        officer = make_user(
            name=officer_name,
            email="{}.officer@civicdesk.example".format(officer_name.lower().replace(" ", ".")),
            role="Officer",
            status="active",
            password_hash=seed_password_hash,
            now=now,
            rng=rng,
            profile_index=profile_index,
            department_id=department_id,
            designation="{} Ward Officer".format(department_name.split()[0]),
            created_days_ago=420,
        )
        profile_index += 1
        worker = make_user(
            name=worker_name,
            email="{}.worker@civicdesk.example".format(worker_name.lower().replace(" ", ".")),
            role="Worker",
            status="active",
            password_hash=seed_password_hash,
            now=now,
            rng=rng,
            profile_index=profile_index,
            department_id=department_id,
            designation="{} Field Worker".format(department_name.split()[0]),
            created_days_ago=300,
        )
        profile_index += 1
        officers[department_name] = officer
        workers[department_name] = worker
        if departments[department_name].user_id is None:
            departments[department_name].user_id = officer.id

    # Include the real account lifecycle states used by the registration and
    # approval screens, without assigning pending/suspended staff to work.
    make_user(
        name="Kiran Bhat",
        email="kiran.bhat.officer@civicdesk.example",
        role="Officer",
        status="pending",
        password_hash=seed_password_hash,
        now=now,
        rng=rng,
        profile_index=11,
        department_id=departments["Sanitation Department"].id,
        designation="Assistant Sanitation Officer",
        created_days_ago=2,
    )
    make_user(
        name="Ramesh Yadav",
        email="ramesh.yadav.worker@civicdesk.example",
        role="Worker",
        status="suspended",
        password_hash=seed_password_hash,
        now=now,
        rng=rng,
        profile_index=12,
        department_id=departments["Roads & Infrastructure"].id,
        designation="Road Maintenance Worker",
        created_days_ago=250,
    )

    citizens = []
    for index, profile in enumerate(PROFILES[:8]):
        name = profile[0]
        citizens.append(
            make_user(
                name=name,
                email="{}.citizen@example.com".format(name.lower().replace(" ", ".")),
                role="Citizen",
                status="active",
                password_hash=seed_password_hash,
                now=now,
                rng=rng,
                profile_index=13 + index,
                designation=None,
                created_days_ago=30 + index * 12,
            )
        )
    db.session.commit()

    # Each category follows the same routing map used by api_citizen.py.
    categories = list(CATEGORY_DEPARTMENTS)
    complaints = []
    areas = [location[1] for location in WARD_LOCATIONS]
    visit_times = ["Morning", "Afternoon", "Evening", ""]
    for index in range(32):
        category = categories[index % len(categories)]
        department_name = CATEGORY_DEPARTMENTS[category]
        status = COMPLAINT_STATUSES[index % len(COMPLAINT_STATUSES)]
        priority = PRIORITIES[(index * 3 + 1) % len(PRIORITIES)]
        citizen = citizens[index % len(citizens)]
        ward, area, street, landmark = WARD_LOCATIONS[index % len(WARD_LOCATIONS)]
        issue = ISSUES[category]
        created_at = random_past(rng, now, 3, 75)
        age_days = max(1, (now.date() - created_at.date()).days)
        incident_date = created_at.date() - timedelta(days=rng.randint(0, min(5, age_days)))
        officer = None if status == "Pending" else officers[department_name]
        progressed = status != "Pending"
        updated_at = (
            min(now, created_at + timedelta(hours=rng.randint(5, 96)))
            if progressed
            else None
        )
        is_escalated = status in ("Pending", "Under Review") and priority in ("High", "Emergency")
        complaint = Complaint(
            title=issue,
            category=category,
            description=(
                "{} at {}, {}, Mumbai. Residents have requested inspection and "
                "timely action from the municipal team.".format(issue, street, area)
            ),
            priority=priority,
            department=department_name,
            location="{}, {}, {}, Mumbai".format(street, area, ward),
            city="Mumbai",
            ward=ward,
            area=area,
            street=street,
            landmark=landmark,
            incident_date=incident_date,
            visit_time=visit_times[index % len(visit_times)],
            urgency_note=(
                "Please inspect promptly; the issue may affect pedestrian safety."
                if priority in ("High", "Emergency")
                else None
            ),
            created_by=citizen.id,
            assigned_officer=officer.id if officer else None,
            status=status,
            is_escalated=is_escalated,
            created_at=created_at,
            updated_at=updated_at,
        )
        db.session.add(complaint)
        complaints.append((complaint, citizen, officer, department_name, status, index))
    db.session.flush()

    # Complaint history is a valid, chronological path ending at the current
    # status; every complaint also has at least one uploaded image.
    remarks = {
        "Pending": "Complaint received and queued for department review.",
        "Under Review": "Ward staff are verifying the report and location.",
        "Assigned": "Complaint assigned to the responsible ward officer.",
        "In Progress": "Field team has started work at the reported location.",
        "Resolved": "Repair or service action completed and verified.",
        "Closed": "Case closed after completion of the municipal action.",
    }
    for complaint, citizen, officer, department_name, status, index in complaints:
        end_index = STATUS_CHAIN.index(status)
        status_steps = STATUS_CHAIN[: end_index + 1]
        if status == "Closed":
            status_steps = STATUS_CHAIN
        start = complaint.created_at
        elapsed = (complaint.updated_at - start) if complaint.updated_at else timedelta(0)
        for step_index, new_status in enumerate(status_steps):
            changed_at = start + elapsed * (step_index / max(len(status_steps) - 1, 1))
            db.session.add(
                StatusLog(
                    complaint_id=complaint.id,
                    old_status=status_steps[step_index - 1] if step_index else None,
                    new_status=new_status,
                    remark=remarks[new_status],
                    changed_at=changed_at,
                )
            )

        db.session.add(
            ComplaintImages(
                complaint_id=complaint.id,
                image_url="https://picsum.photos/seed/civicdesk-{}/800/600".format(complaint.id),
                uploaded_at=complaint.created_at,
            )
        )
        if index % 4 == 0:
            db.session.add(
                ComplaintImages(
                    complaint_id=complaint.id,
                    image_url="https://picsum.photos/seed/civicdesk-{}-detail/800/600".format(complaint.id),
                    uploaded_at=complaint.created_at + timedelta(minutes=8),
                )
            )

        if officer and status in ("Under Review", "Assigned", "In Progress", "Resolved", "Closed"):
            db.session.add(
                OfficerNote(
                    complaint_id=complaint.id,
                    author_id=officer.id,
                    text=(
                        "Site inspection noted at {}. Coordinate with the {} team "
                        "and update the resident after the next visit."
                    ).format(complaint.area, department_name.lower()),
                    created_at=complaint.updated_at or complaint.created_at,
                )
            )

        if status in ("Assigned", "In Progress", "Resolved", "Closed"):
            worker = workers[department_name]
            complete = status in ("Resolved", "Closed")
            db.session.add(
                Assignment(
                    complaint_id=complaint.id,
                    worker_id=worker.id,
                    assigned_by=officer.id,
                    assigned_at=complaint.created_at + timedelta(hours=2),
                    expected_completion_date=complaint.created_at.date() + timedelta(days=3),
                    expected_duration="3 Days",
                    internal_remarks="Coordinate with the ward office before closing the site visit.",
                    checklist_verified=True,
                    checklist_materials=complete,
                    checklist_location=True,
                    checklist_notified=complete,
                )
            )

        if status in ("Resolved", "Closed"):
            rating = 3 + (index % 3)
            db.session.add(
                Feedback(
                    complaint_id=complaint.id,
                    rating=rating,
                    service_ratings=json.dumps(
                        {"quality": rating, "response": max(2, rating - 1)},
                        separators=(",", ":"),
                        sort_keys=True,
                    ),
                    categories=json.dumps(
                        ["Timely update", "Problem addressed"] if rating >= 4 else ["Could be faster"]
                    ),
                    comments=(
                        "The ward team resolved the issue. Thank you for the update."
                        if rating >= 4
                        else "The issue was addressed; response time could improve."
                    ),
                    improvement="Please share an estimated completion date earlier." if rating == 3 else None,
                    would_recommend="Yes" if rating >= 4 else "Maybe",
                    is_anonymous=index % 5 == 0,
                    submitted_at=complaint.updated_at or complaint.created_at,
                )
            )

        notification_events = [
            ("submitted", "Complaint received", complaint.created_at),
        ]
        if status != "Pending":
            notification_events.append(("verified", "Complaint verified by ward staff", complaint.created_at + timedelta(hours=1)))
        if status in ("Assigned", "In Progress", "Resolved", "Closed"):
            notification_events.append(("assigned", "A field team has been assigned to your complaint", complaint.created_at + timedelta(hours=2)))
        if status in ("Resolved", "Closed"):
            notification_events.append(("resolved", "Municipal action has been completed", complaint.updated_at or complaint.created_at))
        for event_index, (event_type, message, event_time) in enumerate(notification_events):
            db.session.add(
                Notification(
                    user_id=citizen.id,
                    complaint_id=complaint.id,
                    title="{}: CMP-{:05d}".format(message, complaint.id),
                    message="{} — {}".format(message, complaint.title),
                    type=event_type,
                    is_read=(index + event_index) % 3 == 0,
                    created_at=event_time,
                )
            )

        db.session.add(
            ActivityLog(
                user_id=citizen.id,
                complaint_id=complaint.id,
                activity_type="complaint_submitted",
                description="Submitted complaint CMP-{:05d} for {}.".format(complaint.id, complaint.area),
                ip_address="203.0.113.{}".format(10 + index % 200),
                created_at=complaint.created_at,
            )
        )
        if status in ("Resolved", "Closed"):
            db.session.add(
                ActivityLog(
                    user_id=citizen.id,
                    complaint_id=complaint.id,
                    activity_type="feedback_submitted",
                    description="Submitted feedback for complaint CMP-{:05d}.".format(complaint.id),
                    ip_address="203.0.113.{}".format(10 + index % 200),
                    created_at=complaint.updated_at or complaint.created_at,
                )
            )
    db.session.commit()

    # Include pending, approved, rejected, and withdrawn transfer requests.
    application_statuses = ["Pending", "Approved", "Rejected", "Withdrawn"]
    active_departments = [
        department for department in departments.values()
        if department.status == "Active"
    ]
    active_workers = list(workers.values())
    for index, status in enumerate(application_statuses):
        worker = active_workers[index]
        target_department = active_departments[(index + 1) % len(active_departments)]
        applied_at = random_past(rng, now, 4, 45)
        reviewed = status in ("Approved", "Rejected")
        db.session.add(
            DepartmentApplication(
                worker_id=worker.id,
                department_id=target_department.id,
                status=status,
                message="I would like to contribute my field experience to {}.".format(
                    target_department.department_name
                ),
                remark=(
                    "Transfer approved after the ward roster review."
                    if status == "Approved"
                    else "Current staffing requirements do not permit this transfer."
                    if status == "Rejected"
                    else None
                ),
                applied_at=applied_at,
                reviewed_at=applied_at + timedelta(days=2) if reviewed else None,
                reviewed_by=admin.id if reviewed else None,
            )
        )
        activity_type = {
            "Pending": "department_application_submitted",
            "Approved": "department_application_approved",
            "Rejected": "department_application_rejected",
            "Withdrawn": "department_application_withdrawn",
        }[status]
        db.session.add(
            ActivityLog(
                user_id=worker.id,
                activity_type=activity_type,
                description="{} request for {}.".format(
                    status, target_department.department_name
                ),
                ip_address="198.51.100.24",
                created_at=applied_at,
            )
        )

    # Department preferences are one-to-one; create one for every seeded user.
    all_users = User.query.order_by(User.id).all()
    for index, user in enumerate(all_users):
        db.session.add(
            NotificationPreference(
                user_id=user.id,
                email=True,
                push=index % 5 != 0,
                alerts=True,
                security=True,
                dept_updates=user.role in ("Officer", "Worker"),
                weekly_reports=user.role in ("Admin", "Officer"),
                updated_at=random_past(rng, now, 1, 30),
            )
        )

    # Demo revoked-token identifiers are deterministic and are not valid JWTs.
    for index, user in enumerate([admin, citizens[0], officers["Sanitation Department"]]):
        db.session.add(
            TokenBlocklist(
                jti=str(uuid.uuid5(uuid.NAMESPACE_URL, "civicdesk-demo-revoked-{}".format(index))),
                user_id=user.id,
                expires_at=now + timedelta(days=7 + index),
                created_at=random_past(rng, now, 1, 8),
            )
        )

    # Expired hashes let the reset-flow screens show realistic records without
    # leaving a usable one-time code in the seeded database.
    for index, email in enumerate(
        ["reset.request.1@example.com", "reset.request.2@example.com", "reset.request.3@example.com"]
    ):
        created_at = random_past(rng, now, 2, 8)
        db.session.add(
            PasswordResetOTP(
                email=email,
                otp_hash=generate_password_hash(secrets.token_urlsafe(24)),
                attempts=index,
                expires_at=created_at - timedelta(minutes=5),
                created_at=created_at,
            )
        )

    contact_messages = [
        ("Asha Kulkarni", "asha.kulkarni@example.com", "Streetlight outage", "The streetlight outside our housing society has been off for four evenings."),
        ("Imran Shaikh", "imran.shaikh@example.com", "Water supply query", "Could you share the expected restoration time for the water line repair in our lane?"),
        ("Ritu Nair", "ritu.nair@example.com", "Public garden maintenance", "The walking path near the garden entrance needs cleaning and minor repairs."),
        ("Sameer Patil", "sameer.patil@example.com", "Complaint tracking help", "Please advise how residents can add an update to an existing complaint."),
    ]
    for index, (name, email, subject, message) in enumerate(contact_messages):
        db.session.add(
            ContactMessage(
                name=name,
                email=email,
                subject=subject,
                message=message,
                is_read=index % 2 == 0,
                created_at=random_past(rng, now, 1, 20),
            )
        )

    announcement_specs = [
        ("Monsoon drain inspection schedule", "Maintenance", "Important", "All Users", "Published", True),
        ("Public safety advisory for heavy rainfall", "Alert", "Emergency", "Citizens", "Published", True),
        ("Updated ward office service hours", "General", "Normal", "All Users", "Published", False),
        ("Worker field safety refresher", "Policy", "Important", "Workers", "Scheduled", False),
        ("Draft: Citizen service satisfaction survey", "General", "Normal", "Citizens", "Draft", False),
        ("Completed water-pipeline maintenance notice", "Maintenance", "Normal", "All Users", "Archived", False),
    ]
    for index, (title, category, priority, audience, status, is_pinned) in enumerate(announcement_specs):
        created_at = random_past(rng, now, 45, 90) if status == "Archived" else random_past(rng, now, 3, 90)
        publish_at = (
            now + timedelta(days=4)
            if status == "Scheduled"
            else created_at if status in ("Published", "Archived") else None
        )
        expiry_at = (
            created_at + timedelta(days=14)
            if status == "Archived"
            else now + timedelta(days=30) if status == "Published" else None
        )
        announcement = Announcement(
            title=title,
            summary="CivicDesk update for Mumbai residents and municipal field teams.",
            content=(
                "{}. Residents can contact their ward office or submit a service request "
                "through CivicDesk for follow-up by the relevant municipal department."
            ).format(title),
            category=category,
            priority=priority,
            audience=audience,
            status=status,
            is_pinned=is_pinned,
            views=[184, 96, 73, 0, 0, 42][index],
            publish_at=publish_at,
            expiry_at=expiry_at,
            author_id=admin.id,
            created_at=created_at,
            updated_at=created_at if status != "Draft" else None,
        )
        db.session.add(announcement)
        if status in ("Published", "Scheduled", "Archived"):
            activity_type = {
                "Published": "announcement_published",
                "Scheduled": "announcement_scheduled",
                "Archived": "announcement_archived",
            }[status]
            db.session.add(
                ActivityLog(
                    user_id=admin.id,
                    activity_type=activity_type,
                    description="{} announcement '{}'.".format(status, title),
                    ip_address="198.51.100.10",
                    created_at=created_at,
                )
            )

    # Successful sessions use documentation-only IP ranges; failed attempts
    # have no expiry or last-active timestamp, matching the login flow.
    session_users = [admin] + list(officers.values())[:3] + citizens[:4]
    for index, user in enumerate(session_users):
        created_at = random_past(rng, now, 0, 12)
        db.session.add(
            LoginSession(
                user_id=user.id,
                jti=None,
                device=["Desktop", "Mobile", "Tablet"][index % 3],
                os=["Windows", "Android", "iOS"][index % 3],
                browser=["Chrome", "Chrome", "Safari"][index % 3],
                ip_address="192.0.2.{}".format(10 + index),
                status="Success",
                created_at=created_at,
                last_active_at=min(now, created_at + timedelta(minutes=45 + index * 10)),
                expires_at=created_at + timedelta(days=30),
                revoked_at=created_at + timedelta(days=1) if index == 2 else None,
            )
        )
    for index in range(3):
        user = citizens[index]
        db.session.add(
            LoginSession(
                user_id=user.id,
                device=["Mobile", "Desktop", "Mobile"][index],
                os=["Android", "Windows", "iOS"][index],
                browser=["Chrome", "Edge", "Safari"][index],
                ip_address="203.0.113.{}".format(40 + index),
                status="Failed",
                created_at=random_past(rng, now, 1, 6),
            )
        )

    db.session.commit()
    print("CivicDesk demo data seeded successfully.")
    print("  Departments: {}".format(Department.query.count()))
    print("  Users: {}".format(User.query.count()))
    print("  Complaints: {}".format(Complaint.query.count()))
    print("  Administrator account was configured from ADMIN_NAME and ADMIN_EMAIL.")
    print("  Demo accounts use the password configured by SEED_DEFAULT_PASSWORD.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Seed CivicDesk with India-based demo data.")
    parser.add_argument("--reset", action="store_true", help="Recreate mapped tables before seeding.")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for reproducible generated values.")
    options = parser.parse_args()

    with app.app_context():
        db.create_all()
        if options.reset:
            reset_db()
        seed(options.seed)
