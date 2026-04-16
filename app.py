"""Маршруты веб-приложения школьного журнала."""

from flask import render_template, request, redirect
from werkzeug.wrappers import Response

from config import app, db, grades
from crud import class_crud, subject_crud, journal_crud, student_crud


@app.route('/')
def index() -> str:
    """Главная страница с выбором класса и предмета.

    Returns:
        HTML-страница со списком классов и предметов.
    """
    classes = class_crud.get_all()

    return render_template(
        'index.html',
        classes=classes
    )

@app.route('/make_journal_note/<int:class_id>/<int:subject_id>')
def make_journal_note(class_id: int, subject_id: int) -> str:
    """Страница создания записи в журнале.

    Args:
        class_id: Идентификатор класса.
        subject_id: Идентификатор предмета.

    Returns:
        HTML-страница с формой добавления оценки.
    """
    students = student_crud.get_by_class(class_id)

    return render_template(
        'make_journal_note.html',
        students=students,
        class_id=class_id,
        subject_id=subject_id,
        grades=grades
    )

@app.route('/make_data')
def make_data() -> str:
    """Страница создания классов, учеников и предметов.

    Returns:
        HTML-страница с формами создания данных.
    """
    classes = class_crud.get_all()
    subjects = subject_crud.get_all()

    return render_template(
        'make_data.html',
        classes=classes,
        subjects=subjects
    )

@app.route('/journal/<int:class_id>/<int:subject_id>')
def journal(class_id: int, subject_id: int) -> str:
    """Страница журнала с оценками по классу и предмету.

    Args:
        class_id: Идентификатор класса.
        subject_id: Идентификатор предмета.

    Returns:
        HTML-страница с записями журнала.
    """
    records = journal_crud.get_all_by_class_and_subject(class_id, subject_id)

    return render_template(
        'journal.html',
        records=records,
        class_id=class_id,
        subject_id=subject_id
    )

@app.route('/add_journal_note', methods=['POST'])
def add_journal_note() -> Response:
    """Обработчик добавления оценки в журнал.

    Returns:
        Редирект на страницу создания записи.
    """
    student_id = int(request.form['student_id'])
    subject_id = int(request.form['subject_id'])
    class_id = int(request.form['class_id'])
    grade = float(request.form['grade'])

    journal_crud.create(student_id, subject_id, grade)

    return redirect(f'/make_journal_note/{class_id}/{subject_id}')

@app.route('/create_subject', methods=['POST'])
def create_subject() -> Response:
    """Обработчик создания нового предмета и привязки к классу.

    Returns:
        Редирект на страницу создания данных.
    """
    name = request.form['name']
    class_id = int(request.form['class_id'])

    subject = subject_crud.create(name)
    class_ = class_crud.get(class_id)

    class_.subjects.append(subject)  # type: ignore[union-attr]
    db.session.commit()

    return redirect('/make_data')

@app.route('/create_class', methods=['POST'])
def create_class() -> Response:
    """Обработчик создания нового класса.

    Returns:
        Редирект на страницу создания данных.
    """
    name = request.form['name']
    class_crud.create(name)
    return redirect('/make_data')

@app.route('/create_student', methods=['POST'])
def create_student() -> Response:
    """Обработчик создания нового ученика.

    Returns:
        Редирект на страницу создания данных.
    """
    name = request.form['name']
    class_id = int(request.form['class_id'])
    student_crud.create(name, class_id)
    return redirect('/make_data')


# with app.app_context():
#     db.create_all()

