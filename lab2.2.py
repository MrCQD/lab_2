from xml.dom.minidom import parse, parseString


def parse_currency():
    dom1 = parse("C:/Users/Gleb/Desktop/currency.xml")
    valute = dom1.getElementsByTagName("Valute")

    num_code = []
    char_code = []

    for i in valute:
        num = i.getElementsByTagName("NumCode")[0].firstChild.nodeValue
        char = i.getElementsByTagName("CharCode")[0].firstChild.data

        num_code.append(int(num))
        char_code.append(char)

    print("NumCode:", num_code)
    print("CharCode:", char_code)


if __name__ == '__main__':
    parse_currency()