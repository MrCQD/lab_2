import csv
import random
import datetime


def long_name(book_list):
    count = 0
    book_list.seek(0)
    reader = csv.DictReader(book_list, delimiter=';')
    for row in reader:
        if len(row["Название"]) > 30:
            count += 1
    print(count)


def search_author(book_list):
    book_list.seek(0)
    reader = csv.DictReader(book_list, delimiter=';')
    author = input("Автор: ")
    found = False
    for row in reader:
        price = float(row["Цена поступления"])
        if author.lower() in row["Автор"].lower() and price >= 200:
            print(f'{row["Автор"]} ; {row["Название"]} - {price} рублей')
            found = True
    if not found:
        print("Книг этого автора не найдено.")


def generate_links(book_list):
    book_list.seek(0)
    reader = list(csv.DictReader(book_list, delimiter=';'))
    links = []
    for row in random.sample(reader,20):
        links.append(f'{row['Автор']};  {row['Название']} - {row['Дата поступления'][6:10]}')
    with open('C:/Users/Gleb/Desktop/result.txt','w') as output:
        for i,link in enumerate(links,1):
            output.write(f"{i}) {link}\n")


if __name__ == '__main__':
    with open("C:/Users/Gleb/Desktop/books.csv") as book_list:
        #long_name(book_list)
        #search_author(book_list)
        generate_links(book_list)

