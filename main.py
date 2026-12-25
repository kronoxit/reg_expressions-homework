"""Очистка и объединение контактов адресной книги."""

import csv
import re


PHONE_PATTERN = (
    r'(\+7|8)[\s-]*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})'
)
PHONE_SUB = r'+7(\2)\3-\4-\5'
EXT_PATTERN = r'\s*\(?доб\.?\s*(\d+)\)?'
EXT_SUB = r' доб.\1'


def format_phone(phone):
    """Привести телефон к формату +7(999)999-99-99 [доб.9999]."""
    result = re.sub(PHONE_PATTERN, PHONE_SUB, phone)
    result = re.sub(EXT_PATTERN, EXT_SUB, result, flags=re.IGNORECASE)
    return result.strip()


def normalize_contacts(contacts_list):
    """Разбить ФИО, отформатировать телефоны и объединить дубли."""
    header = contacts_list[0]
    unique_contacts = {}

    for contact in contacts_list[1:]:
        full_name = ' '.join(contact[:3]).split()
        while len(full_name) < 3:
            full_name.append('')

        row = full_name[:3] + contact[3:7]
        row[5] = format_phone(row[5])

        key = (row[0], row[1])
        if key not in unique_contacts:
            unique_contacts[key] = row
        else:
            existing = unique_contacts[key]
            for index, value in enumerate(row):
                if not existing[index] and value:
                    existing[index] = value

    return [header] + list(unique_contacts.values())


def main():
    """Прочитать, обработать и сохранить адресную книгу."""
    with open('phonebook_raw.csv', encoding='utf-8') as file:
        rows = csv.reader(file, delimiter=',')
        contacts_list = list(rows)

    cleaned_contacts = normalize_contacts(contacts_list)

    with open('phonebook.csv', 'w', encoding='utf-8', newline='') as file:
        datawriter = csv.writer(file, delimiter=',')
        datawriter.writerows(cleaned_contacts)


if __name__ == '__main__':
    main()