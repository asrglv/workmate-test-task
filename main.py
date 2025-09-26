#! /usr/bin/env python3

import csv, argparse, os
from tabulate import tabulate


QUANTITY_COLUMNS = 5
MAX_GRADE = 5
MIN_GRADE = 0
STUDENT_INDEX = 0
SUBJECT_INDEX = 1
TEACHER_INDEX = 2
DATE_INDEX = 3
GRADE_INDEX = 4

def report_type_is_valid(report: str) -> bool:
    """
    Функция принимает тип отчета в виде строки и проверяет, является ли
    он допустимым значением.
    """
    if report not in ['student-performance', 'teacher-performance',
                      'course-performance']:
        print('Invalid type report.')
        return False
    return True

def files_is_valid(files_list: list) -> bool:
    """
    Функция принимает список файлов и проверяет, существуют ли файлы и имеют ли
    они расширение csv.
    """
    for file in files_list:
        if not os.path.exists(file):
            print(f'File {file} does not exist.')
            return False
        ext = file.split('.')[-1]
        if ext != 'csv':
            print(f'Invalid file type: Extension {ext} does not support.')
            return False
    return True

def row_is_valid(row: list, row_number: int, file: str) -> bool:
    """
    Функция проверяет, что строка содержит ожидаемое количество столбцов
    и что каждый элемент в строке имеет правильный тип данных.
    Если обнаружена ошибка, будет выведено сообщение об ошибке,
    содержащее имя файла, номер строки, и некорректный элемент.
    """
    error_messages = []
    flag = True

    if len(row) != QUANTITY_COLUMNS:
        print(f'Error in file {file}, line {row_number}: {row}.')
        print(f'Error detail: quantity columns is {len(row)}, '
              f'needs to be {QUANTITY_COLUMNS}.')
        return False
    if not row[STUDENT_INDEX].replace(' ', '').isalpha():
        error_messages.append(f'Value \'{row[STUDENT_INDEX]}\' needs to be '
                              f'a string type.')
        flag = False
    if not row[SUBJECT_INDEX].replace(' ', '').isalpha():
        error_messages.append(f'Value \'{row[SUBJECT_INDEX]}\' needs to be '
                              f'a string type.')
        flag = False
    if not row[TEACHER_INDEX].replace(' ', '').isalpha():
        error_messages.append(f'Value \'{row[TEACHER_INDEX]}\' needs to be '
                              f'a string type.')
        flag = False
    if not row[DATE_INDEX].replace('-', '').isdigit():
        error_messages.append(f'Value \'{row[DATE_INDEX]}\' needs to be '
                              f'a date type.')
        flag = False
    if not row[GRADE_INDEX].isdigit():
        error_messages.append(f'Value \'{row[GRADE_INDEX]}\' needs to be '
                              f'a numeric type.')
        flag = False
    elif not (int(row[GRADE_INDEX]) >= MIN_GRADE
              and int(row[GRADE_INDEX]) <= MAX_GRADE):
        error_messages.append(f"Value '{row[GRADE_INDEX]}' must be within "
                              f"the range 0...{MAX_GRADE}.")
        flag = False
    if flag:
        return True
    print(f'Error: invalid data type in line {row_number} ({row}) '
          f'in file {file}.')
    for message in error_messages:
        print(message)
    return False

def extract_data(files_list: list) -> list:
    """
    Функция проходит по списку файлов, извлекает данные из каждого файла
    и проверяет строки на наличие ошибок.
    Если обнаружена ошибка (несоответствие количества столбцов или типов данных),
    будет выведено сообщение с ошибками, после чего скрипт завершится с кодом 1.
    """
    data = []
    for file in files_list:
        with open(file, 'r') as f:
            reader = csv.reader(f)
            next(reader, None)
            row_number = 2
            for row in reader:
                if not row_is_valid(row, row_number, file):
                    exit(1)
                data.append(
                    [row_element for
                     row_element in map(lambda x: x.strip(), row)]
                )
                row_number += 1
    return data

def get_column_indexes_by_report_type(report_type: str) -> tuple:
    """
    Функция принимает тип отчета и возвращает кортеж с индексами, которые
    соответствуют данному типу отчета.
    """
    if report_type == 'student-performance':
        return STUDENT_INDEX, GRADE_INDEX
    elif report_type == 'teacher-performance':
        return TEACHER_INDEX, GRADE_INDEX
    elif report_type == 'course-performance':
        return SUBJECT_INDEX, GRADE_INDEX

def transform_data(data: list, report_type: str) -> list:
    """
    Функция принимает список исходных данных и возвращает отфильтрованный список кортежей,
    где первое значение — это имя студента/преподавателя или наименование учебного предмета,
    а второе значение — список оценок, связанных с этим именем/предметом.
    """
    name_index, grade_index = get_column_indexes_by_report_type(report_type)
    filtered_data = {}
    for row in data:
        filtered_data.setdefault(
            row[name_index], []
        ).append(int(row[grade_index]))
    return [(name, grades) for name, grades in filtered_data.items()]

def compute_averages(data: list) -> list:
    """
    Функция принимает список данных, где каждое значение представляет собой кортеж из имени (или предмета)
    и списка оценок, и возвращает список кортежей с вычисленными средними оценками.
    """
    return [(i[0], round(sum(i[1]) / len(i[1]), 1)) for i in data]

def sort_by_average_grade(data: list) -> list:
    """
    Функция принимает список данных, где каждое значение представляет собой кортеж из имени (или предмета)
    и средней оценки, и возвращает отсортированный список кортежей, используя алгоритм рекурсивный сортировки.
    """
    if len(data) < 2:
        return data
    point = data[0]
    lt = [i for i in data[1:] if i[1] <= point[1]]
    gt = [i for i in data[1:] if i[1] > point[1]]
    return sort_by_average_grade(gt) + [point] + sort_by_average_grade(lt)

def generate_report_data(files: list, report_type: str) -> list:
    """
    Функция ринимает список файлов и тип отчета, выполняет проверку корректности данных,
    извлекает исходные данные из файлов, преобразует их в нужный формат, вычисляет
    средние оценки и сортирует результаты. Возвращает отсортированный список кортежей.
    """
    if report_type_is_valid(report_type) and files_is_valid(files):
        raw_data = extract_data(files)
        clean_data = transform_data(raw_data, report_type)
        averaged_data = compute_averages(clean_data)
        return sort_by_average_grade(averaged_data)
    else:
        exit(1)

def display_report(data: list):
    """
    Принимает отсортированный список кортежей и отображает его в виде таблицы с
    использованием модуля tabulate.
    """
    headers = ['Name', 'Average Grade']
    data_with_indexes = [(i + 1,k[0], k[1]) for i, k in enumerate(data)]
    print(tabulate(data_with_indexes, headers=headers, tablefmt='grid', floatfmt='.1f'))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='test')
    parser.add_argument('-f', '--files', nargs='+', required=True)
    parser.add_argument('-r', '--report', required=True)
    args = parser.parse_args()

    report_data = generate_report_data(args.files, args.report)
    display_report(report_data)