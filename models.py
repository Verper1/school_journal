"""Модели базы данных школьного журнала."""

from config import db

class_subject = db.Table(
    'class_subject',
    db.Column('class_id', db.Integer, db.ForeignKey('class.id')),
    db.Column('subject_id', db.Integer, db.ForeignKey('subject.id'))
)


class Class(db.Model):  # type: ignore[name-defined]
    """Модель школьного класса.

    Attributes:
        id: Уникальный идентификатор класса.
        name: Название класса (например, "9А").
        subjects: Список предметов, привязанных к классу.
    """

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    subjects = db.relationship(
        'Subject',
        secondary=class_subject,
        backref='classes'
    )


class Subject(db.Model):  # type: ignore[name-defined]
    """Модель учебного предмета.

    Attributes:
        id: Уникальный идентификатор предмета.
        name: Название предмета (например, "Математика").
    """

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)


class Student(db.Model):  # type: ignore[name-defined]
    """Модель ученика.

    Attributes:
        id: Уникальный идентификатор ученика.
        name: ФИО ученика.
        class_id: Идентификатор класса, к которому привязан ученик.
        class_: Связь с моделью Class.
    """

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    class_id = db.Column(db.Integer, db.ForeignKey('class.id'), nullable=False)

    class_ = db.relationship('Class', backref='students')


class Journal(db.Model):  # type: ignore[name-defined]
    """Модель записи в журнале (оценка).

    Attributes:
        id: Уникальный идентификатор записи.
        student_id: Идентификатор ученика.
        subject_id: Идентификатор предмета.
        grade: Оценка ученика.
        student: Связь с моделью Student.
        subject: Связь с моделью Subject.
    """

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'),
                           nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.id'),
                           nullable=False)
    grade = db.Column(db.Float, nullable=False)

    student = db.relationship('Student', backref='journal_records')
    subject = db.relationship('Subject')
