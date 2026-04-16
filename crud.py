"""CRUD-операции для моделей школьного журнала."""

from abc import ABC, abstractmethod
from typing import Any

from config import db
from models import Class, Journal, Student, Subject


class CRUD(ABC):
    """Абстрактный базовый класс для CRUD-операций."""

    @abstractmethod
    def create(self, *args: Any) -> Any:
        """Создать новую запись."""
        pass

    @abstractmethod
    def get(self, id: int) -> Any:
        """Получить запись по идентификатору.

        Args:
            id: Идентификатор записи.
        """
        pass

    @abstractmethod
    def update(self, *args: Any) -> Any:
        """Обновить существующую запись."""
        pass

    @abstractmethod
    def delete(self, id: int) -> Any:
        """Удалить запись по идентификатору.

        Args:
            id: Идентификатор записи.
        """
        pass


class StudentCRUD(CRUD):
    """CRUD-операции для модели Student."""

    def create(self, name: str, class_id: int) -> Student:
        """Создать нового ученика.

        Args:
            name: ФИО ученика.
            class_id: Идентификатор класса.

        Returns:
            Созданный объект Student.
        """
        new_student = Student(name=name, class_id=class_id)
        db.session.add(new_student)
        db.session.commit()
        return new_student

    def get(self, id: int) -> Student | None:
        """Получить ученика по идентификатору.

        Args:
            id: Идентификатор ученика.

        Returns:
            Объект Student или None, если не найден.
        """
        return db.session.get(Student, id)

    def get_all(self) -> list[Student]:
        """Получить список всех учеников.

        Returns:
            Список объектов Student.
        """
        return Student.query.all()

    def get_by_class(self, class_id: int) -> list[Student]:
        """Получить учеников по идентификатору класса.

        Args:
            class_id: Идентификатор класса.

        Returns:
            Список объектов Student данного класса.
        """
        return Student.query.filter_by(class_id=class_id).all()

    def update(self, id: int, name: str, class_id: int) -> Student | None:
        """Обновить данные ученика.

        Args:
            id: Идентификатор ученика.
            name: Новое ФИО ученика.
            class_id: Новый идентификатор класса.

        Returns:
            Обновленный объект Student или None, если не найден.
        """
        if name is None and class_id is None:
            return Student.query.get(id)

        student = db.session.get(Student, id)
        if not student:
            return None

        if name:
            student.name = name
        if class_id:
            student.class_id = class_id

        db.session.commit()
        return student

    def delete(self, id: int) -> Student | None:
        """Удалить ученика по идентификатору.

        Args:
            id: Идентификатор ученика.

        Returns:
            Удаленный объект Student или None, если не найден.
        """
        student = db.session.get(Student, id)
        if not student:
            return None

        db.session.delete(student)
        db.session.commit()
        return student


class ClassCRUD(CRUD):
    """CRUD-операции для модели Class."""

    def create(self, name: str) -> Class:
        """Создать новый класс.

        Args:
            name: Название класса.

        Returns:
            Созданный объект Class.
        """
        new_class = Class(name=name)
        db.session.add(new_class)
        db.session.commit()
        return new_class

    def get(self, id: int) -> Class | None:
        """Получить класс по идентификатору.

        Args:
            id: Идентификатор класса.

        Returns:
            Объект Class или None, если не найден.
        """
        return db.session.get(Class, id)

    def get_all(self) -> list[Class]:
        """Получить список всех классов.

        Returns:
            Список объектов Class.
        """
        return Class.query.all()

    def update(self, id: int, name: str) -> Class | None:
        """Обновить данные класса.

        Args:
            id: Идентификатор класса.
            name: Новое название класса.

        Returns:
            Обновленный объект Class или None, если не найден.
        """
        if name is None:
            return db.session.get(Class, id)

        class_ = db.session.get(Class, id)
        if not class_:
            return None

        if name:
            class_.name = name

        db.session.commit()
        return class_

    def delete(self, id: int) -> Class | None:
        """Удалить класс по идентификатору.

        Args:
            id: Идентификатор класса.

        Returns:
            Удаленный объект Class или None, если не найден.
        """
        class_ = db.session.get(Class, id)
        if not class_:
            return None

        db.session.delete(class_)
        db.session.commit()
        return class_


class SubjectCRUD(CRUD):
    """CRUD-операции для модели Subject."""

    def create(self, name: str) -> Subject:
        """Создать новый предмет.

        Args:
            name: Название предмета.

        Returns:
            Созданный объект Subject.
        """
        new_subject = Subject(name=name)
        db.session.add(new_subject)
        db.session.commit()
        return new_subject

    def get(self, id: int) -> Subject | None:
        """Получить предмет по идентификатору.

        Args:
            id: Идентификатор предмета.

        Returns:
            Объект Subject или None, если не найден.
        """
        return db.session.get(Subject, id)

    def get_all(self) -> list[Subject]:
        """Получить список всех предметов.

        Returns:
            Список объектов Subject.
        """
        return Subject.query.all()

    def update(self, id: int, name: str) -> Subject | None:
        """Обновить данные предмета.

        Args:
            id: Идентификатор предмета.
            name: Новое название предмета.

        Returns:
            Обновленный объект Subject или None, если не найден.
        """
        if name is None:
            return db.session.get(Subject, id)

        subject = db.session.get(Subject, id)
        if not subject:
            return None

        if name:
            subject.name = name

        db.session.commit()
        return subject

    def delete(self, id: int) -> Subject | None:
        """Удалить предмет по идентификатору.

        Args:
            id: Идентификатор предмета.

        Returns:
            Удаленный объект Subject или None, если не найден.
        """
        subject = db.session.get(Subject, id)
        if not subject:
            return None

        db.session.delete(subject)
        db.session.commit()
        return subject


class JournalCRUD(CRUD):
    """CRUD-операции для модели Journal."""

    def create(self, student_id: int, subject_id: int, grade: float) -> Journal:
        """Создать новую запись в журнале.

        Args:
            student_id: Идентификатор ученика.
            subject_id: Идентификатор предмета.
            grade: Оценка.

        Returns:
            Созданный объект Journal.
        """
        journal_note = Journal(
            student_id=student_id,
            subject_id=subject_id,
            grade=grade
        )
        db.session.add(journal_note)
        db.session.commit()
        return journal_note

    def get(self, id: int) -> Journal | None:
        """Получить запись журнала по идентификатору.

        Args:
            id: Идентификатор записи.

        Returns:
            Объект Journal или None, если не найден.
        """
        return db.session.get(Journal, id)

    def get_all_by_class_and_subject(
        self, class_id: int, subject_id: int
    ) -> list[Journal]:
        """Получить все записи журнала по классу и предмету.

        Args:
            class_id: Идентификатор класса.
            subject_id: Идентификатор предмета.

        Returns:
            Список объектов Journal.
        """
        return db.session.query(Journal).join(Student).filter(
            Student.class_id == class_id,
            Journal.subject_id == subject_id
        ).all()

    def update(
        self, id: int, student_id: int, subject_id: int, grade: float
    ) -> Journal | None:
        """Обновить запись журнала.

        Args:
            id: Идентификатор записи.
            student_id: Новый идентификатор ученика.
            subject_id: Новый идентификатор предмета.
            grade: Новая оценка.

        Returns:
            Обновленный объект Journal или None, если не найден.
        """
        if student_id is None and subject_id is None and grade is None:
            return db.session.get(Journal, id)

        journal_note = db.session.get(Journal, id)
        if not journal_note:
            return None

        if student_id:
            journal_note.student_id = student_id
        if subject_id:
            journal_note.subject_id = subject_id
        if grade:
            journal_note.grade = grade

        db.session.commit()
        return journal_note

    def delete(self, id: int) -> Journal | None:
        """Удалить запись журнала по идентификатору.

        Args:
            id: Идентификатор записи.

        Returns:
            Удаленный объект Journal или None, если не найден.
        """
        journal_note = db.session.get(Journal, id)
        if not journal_note:
            return None

        db.session.delete(journal_note)
        db.session.commit()
        return journal_note


class_crud: ClassCRUD = ClassCRUD()
subject_crud: SubjectCRUD = SubjectCRUD()
student_crud: StudentCRUD = StudentCRUD()
journal_crud: JournalCRUD = JournalCRUD()
