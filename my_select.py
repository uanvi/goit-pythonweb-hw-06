from sqlalchemy.orm import sessionmaker
from sqlalchemy import func, desc, and_
from database import engine
from models import Student, Group, Teacher, Subject, Grade

SessionLocal = sessionmaker(bind=engine)


def select_1():
    """Знайти 5 студентів із найбільшим середнім балом з усіх предметів"""
    db = SessionLocal()
    try:
        result = db.query(
            Student.fullname,
            func.cast(func.avg(Grade.grade), sqlalchemy.Numeric(10,2)).label('avg_grade')
        ).select_from(Student).join(Grade).group_by(Student.id).order_by(
            desc('avg_grade')
        ).limit(5).all()
        return result
    finally:
        db.close()


def select_1():
    """Знайти 5 студентів із найбільшим середнім балом з усіх предметів"""
    db = SessionLocal()
    try:
        result = db.query(
            Student.fullname,
            func.avg(Grade.grade).label('avg_grade')
        ).select_from(Student).join(Grade).group_by(Student.id).order_by(
            desc('avg_grade')
        ).limit(5).all()
        return result
    finally:
        db.close()


def select_2(subject_name):
    """Знайти студента із найвищим середнім балом з певного предмета"""
    db = SessionLocal()
    try:
        result = db.query(
            Student.fullname,
            func.avg(Grade.grade).label('avg_grade')
        ).select_from(Student).join(Grade).join(Subject).filter(
            Subject.name == subject_name
        ).group_by(Student.id).order_by(
            desc('avg_grade')
        ).first()
        return result
    finally:
        db.close()


def select_3(subject_name):
    """Знайти середній бал у групах з певного предмета"""
    db = SessionLocal()
    try:
        result = db.query(
            Group.name,
            func.avg(Grade.grade).label('avg_grade')
        ).select_from(Group).join(Student).join(Grade).join(Subject).filter(
            Subject.name == subject_name
        ).group_by(Group.id).all()
        return result
    finally:
        db.close()


def select_4():
    """Знайти середній бал на потоці (по всій таблиці оцінок)"""
    db = SessionLocal()
    try:
        result = db.query(
            func.avg(Grade.grade).label('avg_grade')
        ).scalar()
        return result
    finally:
        db.close()


def select_5(teacher_name):
    """Знайти які курси читає певний викладач"""
    db = SessionLocal()
    try:
        result = db.query(Subject.name).join(Teacher).filter(
            Teacher.fullname == teacher_name
        ).all()
        return result
    finally:
        db.close()


def select_6(group_name):
    """Знайти список студентів у певній групі"""
    db = SessionLocal()
    try:
        result = db.query(Student.fullname).join(Group).filter(
            Group.name == group_name
        ).all()
        return result
    finally:
        db.close()


def select_7(group_name, subject_name):
    """Знайти оцінки студентів у окремій групі з певного предмета"""
    db = SessionLocal()
    try:
        result = db.query(
            Student.fullname,
            Grade.grade,
            Grade.grade_date
        ).select_from(Student).join(Group).join(Grade).join(Subject).filter(
            and_(Group.name == group_name, Subject.name == subject_name)
        ).all()
        return result
    finally:
        db.close()


def select_8(teacher_name):
    """Знайти середній бал, який ставить певний викладач зі своїх предметів"""
    db = SessionLocal()
    try:
        result = db.query(
            func.avg(Grade.grade).label('avg_grade')
        ).select_from(Grade).join(Subject).join(Teacher).filter(
            Teacher.fullname == teacher_name
        ).scalar()
        return result
    finally:
        db.close()


def select_9(student_name):
    """Знайти список курсів, які відвідує певний студент"""
    db = SessionLocal()
    try:
        result = db.query(Subject.name).select_from(Subject).join(
            Grade
        ).join(Student).filter(
            Student.fullname == student_name
        ).distinct().all()
        return result
    finally:
        db.close()


def select_10(student_name, teacher_name):
    """Список курсів, які певному студенту читає певний викладач"""
    db = SessionLocal()
    try:
        result = db.query(Subject.name).select_from(Subject).join(
            Teacher
        ).join(Grade).join(Student).filter(
            and_(
                Student.fullname == student_name,
                Teacher.fullname == teacher_name
            )
        ).distinct().all()
        return result
    finally:
        db.close()


if __name__ == "__main__":
    # Тестування запитів
    print("1. Top 5 students:")
    for student in select_1():
        print(f"{student.fullname}: {student.avg_grade}")
    
    print("\n2. Best student in Mathematics:")
    result = select_2('Mathematics')
    if result:
        print(f"{result.fullname}: {result.avg_grade}")
    
    print("\n3. Average grade by groups in Mathematics:")
    for group in select_3('Mathematics'):
        print(f"{group.name}: {group.avg_grade}")
    
    print(f"\n4. Overall average grade: {select_4()}")
    
    print("\n5. Subjects taught by first teacher:")
    # Get first teacher name
    db = SessionLocal()
    first_teacher = db.query(Teacher.fullname).first()
    db.close()
    
    if first_teacher:
        subjects = select_5(first_teacher[0])
        for subject in subjects:
            print(subject[0])