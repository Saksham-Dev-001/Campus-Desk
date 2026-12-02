"""Seed latest official college timetables for Section A (CSE & CS) and Section B (AI & DS)
into PostgreSQL (Supabase) and Telegram storage, removing previous entries and files.

Preserves all other branches and college data intact.
"""
import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Latest Timetable Image paths (2026-27 w.e.f. 17/08)
IMG_SEC_A = r"C:\Users\Pravin Sharma\.gemini\antigravity\brain\163b2008-8db2-4ec6-8035-81f6db424879\.user_uploaded\media_1796247391025_e004bfa2.jpg"
IMG_SEC_B = r"C:\Users\Pravin Sharma\.gemini\antigravity\brain\163b2008-8db2-4ec6-8035-81f6db424879\.user_uploaded\media_1796247399973_09eaf0b1.jpg"

COURSE_ID = 1  # B.Tech
YEAR_ID = 1    # 1st Year
SEM_ID = 1     # Sem 1

# Branch mappings:
# Branch code -> (branch_id, section_id, {batch_name: batch_id})
BRANCH_CONFIG = {
    # Section A
    "CSE": (1, 1, {"A1": 1, "A2": 53}),
    "CS":  (2, 5, {"A1": 13, "A2": 63}),
    # Section B
    "AI":  (10, 22, {"B1": 106, "B2": 107}),
    "DS":  (11, 24, {"B1": 108, "B2": 109}),
}

# Schedule format:
# (day, start_time, end_time, room, subject_name, teacher_name, batch_str)
SECTION_A_SCHEDULE = [
    # MONDAY
    ("Mon", "09:35", "10:30", "SL1", "Digital Electronics", "Dr. Gourave Gangil", None),
    ("Mon", "10:30", "11:25", "SL1", "Engineering Mathematics", "Dr. A. H. Khan", None),
    ("Mon", "11:25", "12:20", "SL1", "Programming for Problem Solving", "Mr. Vikas Singh", None),
    ("Mon", "12:20", "13:10", "SL1", "Communication Skills", "Dr. Pankaj Meel", None),
    ("Mon", "13:45", "14:35", "SL1", "Fundamental of Cyber Security & Ethical Hacking", "Mr. Sikander Khan", None),
    ("Mon", "14:35", "15:25", "Library", "Library", None, None),

    # TUESDAY
    ("Tue", "09:35", "10:30", "SL1", "Fundamental of Cyber Security & Ethical Hacking", "Mr. Sikander Khan", None),
    ("Tue", "10:30", "11:25", "SL1", "Engineering Mathematics", "Dr. A. H. Khan", None),
    ("Tue", "11:25", "12:20", "SL1", "Programming for Problem Solving", "Mr. Vikas Singh", None),
    ("Tue", "12:20", "13:10", "SL1", "Problem Solving Class", None, None),
    ("Tue", "13:45", "14:35", "SL1", "Digital Electronics", "Dr. Gourave Gangil", None),
    ("Tue", "14:35", "15:25", "Library", "Library", None, None),

    # WEDNESDAY
    ("Wed", "09:35", "10:30", "SL1", "Engineering Chemistry", "Dr. Sarita Ola", None),
    ("Wed", "10:30", "12:20", "Chem Lab", "Engineering Chemistry Lab", "Dr. Sarita Ola", "A1"),
    ("Wed", "10:30", "12:20", "Comm Lab", "Communication Skills Lab", "Dr. Nisha Poonia", "A2"),
    ("Wed", "12:20", "13:10", "SL1", "Fundamental of Cyber Security & Ethical Hacking", "Mr. Sikander Khan", None),
    ("Wed", "13:45", "14:35", "SL1", "Communication Skills", "Dr. Pankaj Meel", None),
    ("Wed", "14:35", "15:25", "Library", "Library", None, None),

    # THURSDAY
    ("Thu", "09:35", "10:30", "SL1", "Engineering Chemistry", "Dr. Sarita Ola", None),
    ("Thu", "10:30", "11:25", "SL1", "Basics of Computer", None, None),
    ("Thu", "11:25", "12:20", "SL1", "Engineering Chemistry", "Dr. Sarita Ola", None),
    ("Thu", "12:20", "13:10", "SL1", "Digital Electronics", "Dr. Gourave Gangil", None),
    ("Thu", "13:45", "14:35", "SL1", "Communication Skills", "Dr. Pankaj Meel", None),
    ("Thu", "14:35", "15:25", "SL1", "Engineering Mathematics", "Dr. A. H. Khan", None),

    # FRIDAY
    ("Fri", "09:35", "10:30", "SL1", "Engineering Chemistry", "Dr. Sarita Ola", None),
    ("Fri", "10:30", "11:25", "SL1", "Engineering Mathematics", "Dr. A. H. Khan", None),
    ("Fri", "11:25", "12:20", "SL1", "Fundamental of Cyber Security & Ethical Hacking", "Mr. Sikander Khan", None),
    ("Fri", "12:20", "13:10", "SL1", "Digital Electronics", "Dr. Gourave Gangil", None),
    ("Fri", "13:45", "15:25", "Computer Lab", "Programming for Problem Solving Lab", "Mr. Vijay Sharma", "A1"),
    ("Fri", "13:45", "15:25", "Computer Lab", "Programming for Problem Solving Lab", "Mr. Sikander Khan", "A2"),

    # SATURDAY
    ("Sat", "09:35", "10:30", "SL1", "Engineering Chemistry", "Dr. Sarita Ola", None),
    ("Sat", "10:30", "12:20", "Chem Lab", "Engineering Chemistry Lab", "Dr. Sarita Ola", "A2"),
    ("Sat", "10:30", "12:20", "Comm Lab", "Communication Skills Lab", "Dr. Nisha Poonia", "A1"),
    ("Sat", "12:20", "13:10", "SL1", "Programming for Problem Solving", "Mr. Vikas Singh", None),
    ("Sat", "13:45", "14:35", "SL1", "Engineering Mathematics", "Dr. A. H. Khan", None),
    ("Sat", "14:35", "15:25", "Library", "Library", None, None),
]

SECTION_B_SCHEDULE = [
    # MONDAY
    ("Mon", "09:35", "10:30", "SL-4", "Engineering Chemistry", "Dr. Sarita Ola", None),
    ("Mon", "10:30", "12:20", "Chem Lab", "Engineering Chemistry Lab", "Dr. Sarita Ola", "B1"),
    ("Mon", "10:30", "12:20", "Comm Lab", "Communication Skills Lab", "Dr. Nisha Poonia", "B2"),
    ("Mon", "12:20", "13:10", "SL-4", "Engineering Mathematics", "Ms. Rubal Rajora", None),
    ("Mon", "13:45", "14:35", "SL-4", "Communication Skills", "Dr. Pankaj Meel", None),
    ("Mon", "14:35", "15:25", "Library", "Library", None, None),

    # TUESDAY
    ("Tue", "09:35", "11:25", "Chem Lab", "Engineering Chemistry Lab", "Dr. Sarita Ola", "B2"),
    ("Tue", "09:35", "11:25", "Comm Lab", "Communication Skills Lab", "Dr. Nisha Poonia", "B1"),
    ("Tue", "11:25", "12:20", "SL-4", "Engineering Chemistry", "Dr. Sarita Ola", None),
    ("Tue", "12:20", "13:10", "SL-4", "Engineering Mathematics", "Ms. Rubal Rajora", None),
    ("Tue", "13:45", "14:35", "SL-4", "Communication Skills", "Dr. Pankaj Meel", None),
    ("Tue", "14:35", "15:25", "Library", "Library", None, None),

    # WEDNESDAY
    ("Wed", "09:35", "10:30", "SL-4", "Engineering Mathematics", "Ms. Rubal Rajora", None),
    ("Wed", "10:30", "11:25", "SL-4", "Digital Electronics", "Dr. Syed Firoz Haider", None),
    ("Wed", "11:25", "12:20", "SL-4", "Programming for Problem Solving", "Mr. Vikas Singh", None),
    ("Wed", "12:20", "13:10", "SL-4", "Fundamental of Cyber Security & Ethical Hacking", "Mr. Toofan Mukharjee", None),
    ("Wed", "13:45", "15:25", "Computer Lab", "Programming for Problem Solving Lab", "Mr. Vijay Sharma", "B1"),
    ("Wed", "13:45", "15:25", "Computer Lab", "Programming for Problem Solving Lab", "Mr. Sikander Khan", "B2"),

    # THURSDAY
    ("Thu", "09:35", "10:30", "SL-4", "Fundamental of Cyber Security & Ethical Hacking", "Mr. Toofan Mukharjee", None),
    ("Thu", "10:30", "11:25", "SL-4", "Engineering Chemistry", "Dr. Sarita Ola", None),
    ("Thu", "11:25", "12:20", "SL-4", "Programming for Problem Solving", "Mr. Vikas Singh", None),
    ("Thu", "12:20", "13:10", "SL-4", "Digital Electronics", "Dr. Syed Firoz Haider", None),
    ("Thu", "13:45", "14:35", "SL-4", "Engineering Mathematics", "Ms. Rubal Rajora", None),
    ("Thu", "14:35", "15:25", "Library", "Library", None, None),

    # FRIDAY
    ("Fri", "09:35", "10:30", "SL-4", "Engineering Mathematics", "Ms. Rubal Rajora", None),
    ("Fri", "10:30", "11:25", "SL-4", "Engineering Chemistry", "Dr. Sarita Ola", None),
    ("Fri", "11:25", "12:20", "SL-4", "Programming for Problem Solving", "Mr. Vikas Singh", None),
    ("Fri", "12:20", "13:10", "SL-4", "Fundamental of Cyber Security & Ethical Hacking", "Mr. Toofan Mukharjee", None),
    ("Fri", "13:45", "14:35", "SL-4", "Digital Electronics", "Dr. Syed Firoz Haider", None),
    ("Fri", "14:35", "15:25", "Library", "Library", None, None),

    # SATURDAY
    ("Sat", "09:35", "10:30", "SL-4", "Fundamental of Cyber Security & Ethical Hacking", "Mr. Toofan Mukharjee", None),
    ("Sat", "10:30", "11:25", "SL-4", "Digital Electronics", "Dr. Syed Firoz Haider", None),
    ("Sat", "11:25", "12:20", "SL-4", "Problem Solving Class", None, None),
    ("Sat", "12:20", "13:10", "SL-4", "Communication Skills", "Dr. Pankaj Meel", None),
    ("Sat", "13:45", "14:35", "SL-4", "Engineering Mathematics", "Ms. Rubal Rajora", None),
    ("Sat", "14:35", "15:25", "Library", "Library", None, None),
]


def ensure_teachers_and_subjects(db, User, Teacher, Subject):
    new_teachers = [
        ("sarita", "Dr. Sarita Ola", "TCH112", 1),
        ("gourave", "Dr. Gourave Gangil", "TCH113", 1),
        ("rubal", "Ms. Rubal Rajora", "TCH114", 10),
    ]
    for username, name, tch_code, branch_id in new_teachers:
        u = User.query.filter_by(username=username).first()
        if not u:
            u = User(username=username, role="teacher", name=name, active=True)
            u.set_password("password123")
            db.session.add(u)
            db.session.flush()
            print(f"Created user: {name} ({username})")
        t = Teacher.query.filter_by(user_id=u.id).first()
        if not t:
            t = Teacher(
                user_id=u.id,
                teacher_id=tch_code,
                department="B. Tech",
                branch_id=branch_id,
                is_global=False,
            )
            db.session.add(t)
            db.session.flush()
            print(f"Created teacher: {name} ({tch_code})")

    new_subjects = [
        ("Basics of Computer", "BOC-01"),
        ("Problem Solving Class", "PSC-01"),
    ]
    for sname, scode in new_subjects:
        sub = Subject.query.filter_by(name=sname, semester_id=SEM_ID).first()
        if not sub:
            sub = Subject(name=sname, code=scode, branch_id=None, semester_id=SEM_ID)
            db.session.add(sub)
            db.session.flush()
            print(f"Created subject: {sname} ({scode})")

    db.session.commit()

    teacher_map = {}
    for t in Teacher.query.all():
        if t.user:
            teacher_map[t.user.name] = t.id

    subject_map = {}
    for s in Subject.query.filter_by(semester_id=SEM_ID).all():
        subject_map[s.name] = s.id

    return teacher_map, subject_map


def update_all():
    from app import create_app
    from models import (
        db, User, Teacher, Subject, TimetableEntry, FileRecord,
        Notice, Assignment, StudentRequest, AssignmentSubmission
    )
    from services.storage import get_storage_provider

    app = create_app()
    with app.app_context():
        teacher_map, subject_map = ensure_teachers_and_subjects(db, User, Teacher, Subject)

        # 1. Remove previous Section A & B timetable entries (+ rogue entries)
        deleted = TimetableEntry.query.filter(
            db.or_(
                TimetableEntry.branch_id.in_([1, 2, 10, 11]),
                TimetableEntry.section_id.is_(None),
            )
        ).delete(synchronize_session=False)
        print(f"Deleted {deleted} previous timetable entries.")

        # 2. Insert new timetable entries
        count = 0
        for br_code, schedule in [
            ("CSE", SECTION_A_SCHEDULE),
            ("CS", SECTION_A_SCHEDULE),
            ("AI", SECTION_B_SCHEDULE),
            ("DS", SECTION_B_SCHEDULE),
        ]:
            b_id, s_id, batch_map = BRANCH_CONFIG[br_code]
            for day, start, end, room, sub_name, tch_name, batch_str in schedule:
                sub_id = subject_map.get(sub_name)
                if not sub_id:
                    raise ValueError(f"Subject not found: {sub_name}")
                tch_id = teacher_map.get(tch_name) if tch_name else None
                if tch_name and not tch_id:
                    raise ValueError(f"Teacher not found: {tch_name}")
                bt_id = batch_map.get(batch_str) if batch_str else None

                db.session.add(TimetableEntry(
                    day=day,
                    start_time=start,
                    end_time=end,
                    room=room,
                    teacher_id=tch_id,
                    course_id=COURSE_ID,
                    branch_id=b_id,
                    year_id=YEAR_ID,
                    semester_id=SEM_ID,
                    section_id=s_id,
                    batch_id=bt_id,
                    subject_id=sub_id,
                ))
                count += 1

        db.session.commit()
        print(f"Inserted {count} new timetable entries.")

        # 3. Remove previous Official Timetable files from Telegram & DB
        provider = get_storage_provider(app.config)
        print(f"Using storage provider: {provider.name}")
        prev_files = FileRecord.query.filter(FileRecord.filename.like("Official Timetable%")).all()
        for prev in prev_files:
            Notice.query.filter_by(attachment_file_id=prev.id).update({"attachment_file_id": None})
            Assignment.query.filter_by(attachment_file_id=prev.id).update({"attachment_file_id": None})
            StudentRequest.query.filter_by(attachment_file_id=prev.id).update({"attachment_file_id": None})
            AssignmentSubmission.query.filter_by(file_id=prev.id).update({"file_id": None})
            try:
                ok = provider.delete_file(prev.storage_ref)
                print(f"Deleted old Telegram file {prev.filename} (id={prev.id}): {ok}")
            except Exception as ex:
                print(f"Warning deleting {prev.storage_ref}: {ex}")
            db.session.delete(prev)
        db.session.commit()

        # 4. Upload new Official Timetable images to Telegram & register in DB
        admin = User.query.filter_by(role="admin").first()
        admin_id = admin.id if admin else 1

        docs_to_register = [
            ("Official Timetable - Section A (CSE & CS).jpg", IMG_SEC_A),
            ("Official Timetable - Section B (AI & DS).jpg", IMG_SEC_B),
        ]
        for display_name, img_path in docs_to_register:
            if not os.path.exists(img_path):
                raise FileNotFoundError(f"Image not found at {img_path}")
            with open(img_path, "rb") as f:
                data = f.read()
            storage_ref = provider.upload_file(data, display_name, folder_path="_timetable")
            print(f"Uploaded {display_name} via {provider.name} -> {storage_ref}")

            fr = FileRecord(
                filename=display_name,
                original_filename=display_name,
                mime_type="image/jpeg",
                size_bytes=len(data),
                storage_provider=provider.name,
                storage_ref=storage_ref,
                uploaded_by=admin_id,
                status="active",
                course_id=COURSE_ID,
                year_id=YEAR_ID,
                semester_id=SEM_ID,
                branch_id=None,
                section_id=None,
                batch_id=None,
            )
            db.session.add(fr)

        db.session.commit()
        print("New Official Timetable files committed to DB!")


if __name__ == "__main__":
    update_all()
    print("\nALL TIMETABLE TASKS COMPLETED!")
