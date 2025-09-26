import pytest
from sort_grades import (report_type_is_valid,
                         files_is_valid,
                         row_is_valid,
                         extract_data,
                         compute_averages,
                         transform_data,
                         sort_by_average_grade,
                         get_column_indexes_by_report_type,
                         generate_report_data,)


@pytest.fixture()
def get_correct_raw_data():
    return [
        ['Калинина Ольга', 'Английский язык', 'Ковалева Анна',
         '2023-10-10', '5'],
        ['Игнатьев Роман', 'Английский язык', 'Ковалева Анна',
         '2023-10-10', '3'],
        ['Миронова Вероника', 'Английский язык', 'Ковалева Анна',
         '2023-10-10', '4'],

        ['Калинина Ольга', 'География', 'Орлов Сергей',
         '2023-10-11', '4'],
        ['Игнатьев Роман', 'География', 'Орлов Сергей',
         '2023-10-11', '3'],
        ['Миронова Вероника', 'География', 'Орлов Сергей',
         '2023-10-11', '5'],

        ['Калинина Ольга', 'Биология', 'Ткаченко Наталья',
         '2023-10-12', '5'],
        ['Игнатьев Роман', 'Биология', 'Ткаченко Наталья',
         '2023-10-12', '4'],
        ['Миронова Вероника', 'Биология', 'Ткаченко Наталья',
         '2023-10-12', '4'],

        ['Калинина Ольга', 'Английский язык', 'Морозов Дмитрий',
         '2023-10-10', '4'],
        ['Игнатьев Роман', 'Английский язык', 'Морозов Дмитрий',
         '2023-10-10', '2'],
        ['Миронова Вероника', 'Английский язык', 'Морозов Дмитрий',
         '2023-10-10', '5'],
    ]

@pytest.fixture()
def get_incorrect_raw_data():
    return ['Калинина Ольга5', 'Англий3ский язык', '*Ковалева Анна',
         '2023-10-10a', '5d']

@pytest.fixture()
def get_correct_clean_students_data():
    return [
        ('Калинина Ольга', [5, 4, 5, 4]),
        ('Игнатьев Роман', [3, 3, 4, 2]),
        ('Миронова Вероника', [2, 5, 4, 3]),
    ]

@pytest.fixture()
def get_correct_clean_teachers_data():
    return [
        ('Ковалева Анна', [5, 3, 4]),
        ('Орлов Сергей', [4, 3, 5]),
        ('Ткаченко Наталья', [5, 4, 4]),
        ('Морозов Дмитрий', [4, 2, 5]),
    ]

@pytest.fixture()
def get_correct_clean_courses_data():
    return [
        ('Английский язык', [5, 3, 4, 4, 2, 5]),
        ('География', [4, 3, 5]),
        ('Биология', [5, 4, 4]),
    ]

@pytest.fixture()
def get_correct_students_averages():
    return [
        ('Калинина Ольга', 4.7),
        ('Игнатьев Роман', 3.3),
        ('Миронова Вероника', 4.3),
    ]

@pytest.fixture()
def get_correct_teachers_averages():
    return [
        ('Ковалева Анна', 3.6),
        ('Орлов Сергей', 4.1),
        ('Ткаченко Наталья', 3.8),
        ('Морозов Дмитрий', 3.7),
    ]

@pytest.fixture()
def get_correct_courses_averages():
    return [
        ('Английский язык', 3.8),
        ('География', 4.2),
        ('Биология', 4.0),
    ]

@pytest.fixture()
def get_file_1(tmp_path):
    text = ("student_name,subject,teacher_name,date,grade\n"
            "Калинина Ольга,Английский язык,Ковалева Анна,2023-10-10,5\n"
            "Игнатьев Роман,Английский язык,Ковалева Анна,2023-10-10,3\n"
            "Миронова Вероника,Английский язык,Ковалева Анна,2023-10-10,4\n"
            "Калинина Ольга,География,Орлов Сергей,2023-10-11,4\n"
            "Игнатьев Роман,География,Орлов Сергей,2023-10-11,3\n"
            "Миронова Вероника,География,Орлов Сергей,2023-10-11,5\n"
            "Калинина Ольга,Биология,Ткаченко Наталья,2023-10-12,5\n"
            "Игнатьев Роман,Биология,Ткаченко Наталья,2023-10-12,5\n"
            "Миронова Вероника,Биология,Ткаченко Наталья,2023-10-12,3\n")
    file = tmp_path / 'file_1.csv'
    file.write_text(text)
    return file

@pytest.fixture()
def get_file_2(tmp_path):
    text = ("student_name,subject,teacher_name,date,grade\n"
            "Калинина Ольга,Английский язык,Морозов Дмитрий,2023-10-10,4\n"
            "Игнатьев Роман,Английский язык,Морозов Дмитрий,2023-10-10,2\n"
            "Миронова Вероника,Английский язык,Морозов Дмитрий,2023-10-10,5\n")
    file = tmp_path / 'file_2.csv'
    file.write_text(text)
    return file

@pytest.fixture()
def get_bad_file(tmp_path):
    text = ("student_name,subject,teacher_name,date,grade\n"
            "1Калинина Ольга,1Английский язык,1Ковалева Анна,a2023-10-10,5d\n"
            "1Игнатьев Роман,1Английский язык,1Ковалева Анна,a2023-10-10,10\n")
    file = tmp_path / 'bad-file.csv'
    file.write_text(text)
    return file

def test_report_is_valid():
    assert report_type_is_valid('student-performance') == True
    assert report_type_is_valid('teacher-performance') == True
    assert report_type_is_valid('course-performance') == True
    assert report_type_is_valid('bad-performance') == False

def test_files_is_valid(get_file_1, get_file_2):
    files = [str(get_file_1), str(get_file_2)]
    assert files_is_valid(files) == True
    assert files_is_valid(['test.txt']) == False

def test_row_is_valid(get_correct_raw_data, get_incorrect_raw_data):
    incorrect_row = get_incorrect_raw_data
    for row in get_correct_raw_data:
        assert row_is_valid(row, 1, 'file.csv') == True
    assert row_is_valid(incorrect_row, 1, 'file.csv') == False

def test_extract_data():
    assert extract_data(['data/test.csv']) == [
        ['Семенова Елена', 'Английский язык',
         'Ковалева Анна', '2023-10-10', '2'],
        ['Титов Владислав', 'География',
         'Орлов Сергей', '2023-10-12', '3'],
    ]

def test_index_positions_by_report_type():
    assert get_column_indexes_by_report_type('student-performance') == (0, 4)
    assert get_column_indexes_by_report_type('teacher-performance') == (2, 4)
    assert get_column_indexes_by_report_type('course-performance') == (1, 4)

def test_transform_data(get_correct_raw_data):
    data = get_correct_raw_data
    assert transform_data(data, 'student-performance') == [
        ('Калинина Ольга', [5, 4, 5, 4]),
        ('Игнатьев Роман', [3, 3, 4, 2]),
        ('Миронова Вероника', [4, 5, 4, 5]),
    ]
    assert transform_data(data, 'teacher-performance') == [
        ('Ковалева Анна', [5, 3, 4]),
        ('Орлов Сергей', [4, 3, 5]),
        ('Ткаченко Наталья', [5, 4, 4]),
        ('Морозов Дмитрий', [4, 2, 5]),
    ]
    assert transform_data(data, 'course-performance') == [
        ('Английский язык', [5, 3, 4, 4, 2, 5]),
        ('География', [4, 3, 5]),
        ('Биология', [5, 4, 4]),
    ]

def test_compute_averages(get_correct_clean_students_data,
                          get_correct_clean_teachers_data,
                          get_correct_clean_courses_data):
    students_data = get_correct_clean_students_data
    teachers_data = get_correct_clean_teachers_data
    courses_data = get_correct_clean_courses_data
    assert compute_averages(students_data) == [
        ('Калинина Ольга', 4.5),
        ('Игнатьев Роман', 3.0),
        ('Миронова Вероника', 3.5),
    ]
    assert compute_averages(teachers_data) == [
        ('Ковалева Анна', 4.0),
        ('Орлов Сергей', 4.0),
        ('Ткаченко Наталья', 4.3),
        ('Морозов Дмитрий', 3.7),
    ]
    assert compute_averages(courses_data) == [
        ('Английский язык', 3.8),
        ('География', 4.0),
        ('Биология', 4.3),
    ]

def test_recursive_sort(get_correct_students_averages,
                        get_correct_teachers_averages,
                        get_correct_courses_averages):
    students_data = get_correct_students_averages
    teachers_data = get_correct_teachers_averages
    courses_data = get_correct_courses_averages
    assert sort_by_average_grade(students_data) == [
        ('Калинина Ольга', 4.7),
        ('Миронова Вероника', 4.3),
        ('Игнатьев Роман', 3.3),
    ]
    assert sort_by_average_grade(teachers_data) == [
        ('Орлов Сергей', 4.1),
        ('Ткаченко Наталья', 3.8),
        ('Морозов Дмитрий', 3.7),
        ('Ковалева Анна', 3.6),
    ]
    assert sort_by_average_grade(courses_data) == [
        ('География', 4.2),
        ('Биология', 4.0),
        ('Английский язык', 3.8),
    ]

def test_generate_performance(get_file_1, get_file_2, get_bad_file):
    files = [str(get_file_1), str(get_file_2)]
    bad_files = [str(get_bad_file)]
    assert generate_report_data(files, 'student-performance') == [
        ('Калинина Ольга', 4.5),
        ('Миронова Вероника', 4.2),
        ('Игнатьев Роман', 3.2),
    ]
    assert generate_report_data(files, 'teacher-performance') == [
        ('Ткаченко Наталья', 4.3),
        ('Ковалева Анна', 4.0),
        ('Орлов Сергей', 4.0),
        ('Морозов Дмитрий', 3.7),
    ]
    assert generate_report_data(files, 'course-performance') == [
        ('Биология', 4.3),
        ('География', 4.0),
        ('Английский язык', 3.8),
    ]

    with pytest.raises(SystemExit) as exc_info:
        generate_report_data(files, 'bad-performance')
    assert exc_info.value.code == 1

    with pytest.raises(SystemExit) as exc_info:
        generate_report_data(['bad-file.txt'], 'student-performance')
    assert exc_info.value.code == 1

    with pytest.raises(SystemExit) as exc_info:
        generate_report_data(bad_files, 'student-performance')
    assert exc_info.value.code == 1