from faker import Faker
import random
from datetime import datetime, timedelta
from sqlalchemy.orm import sessionmaker
from database import engine, SessionLocal
from models import Group, Student, Teacher, Subject, Grade

fake = Faker()


def seed_database():
    """Fill database with random data"""
    db = SessionLocal()
    
    try:
        # Clear existing data
        db.query(Grade).delete()
        db.query(Student).delete()
        db.query(Subject).delete()
        db.query(Teacher).delete()
        db.query(Group).delete()
        db.commit()
        
        # Create groups
        groups = []
        group_names = ['AD-101', 'AD-102', 'AD-103']
        for name in group_names:
            group = Group(name=name)
            groups.append(group)
            db.add(group)
        
        db.commit()
        
        # Create teachers
        teachers = []
        for _ in range(5):
            teacher = Teacher(fullname=fake.name())
            teachers.append(teacher)
            db.add(teacher)
        
        db.commit()
        
        # Create subjects
        subjects = []
        subject_names = [
            'Mathematics', 'Physics', 'Programming', 'English', 
            'History', 'Chemistry', 'Biology', 'Literature'
        ]
        for name in subject_names:
            subject = Subject(
                name=name,
                teacher_id=random.choice(teachers).id
            )
            subjects.append(subject)
            db.add(subject)
        
        db.commit()
        
        # Create students
        students = []
        for _ in range(45):
            student = Student(
                fullname=fake.name(),
                group_id=random.choice(groups).id
            )
            students.append(student)
            db.add(student)
        
        db.commit()
        
        # Create grades
        for student in students:
            # Each student gets grades in all subjects
            for subject in subjects:
                # Random number of grades per subject (5-20)
                for _ in range(random.randint(5, 20)):
                    grade = Grade(
                        grade=round(random.uniform(2.0, 5.0), 1),
                        grade_date=fake.date_time_between(
                            start_date=datetime.now() - timedelta(days=365),
                            end_date=datetime.now()
                        ),
                        student_id=student.id,
                        subject_id=subject.id
                    )
                    db.add(grade)
        
        db.commit()
        print("Database seeded successfully!")
        
        # Print statistics
        print(f"Created {len(groups)} groups")
        print(f"Created {len(teachers)} teachers")
        print(f"Created {len(subjects)} subjects")
        print(f"Created {len(students)} students")
        print(f"Created grades for all students")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()