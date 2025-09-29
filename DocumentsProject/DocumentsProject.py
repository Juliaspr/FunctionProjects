documents = [
    {'type': 'passport', 'number': '2207 876234', 'name': 'Василий Гупкин'},
    {'type': 'invoice', 'number': '11-2', 'name': 'Геннадий Покемонов'},
    {'type': 'insurance', 'number': '10006', 'name': 'Аристарх Павлов'}
]

directories = {
    "1": ["2207 876234", "11-2"],
    "2": ["10006"],
    "3": None
}


def command_p(command):
    if command == "p":
        number = input("Введите номер документа: ")
        for document in documents:
            if document["number"] == number:
                return {document['name']}
        return "Документ не найден"


def command_s(comand):
    number = input("Введите номер документа: ")
    for key in directories.keys():
        values_list = directories[key]
        if values_list is not None:
            for i in values_list:
                if i == number:
                    print(key)


def command_l(command):
    if command == "l":
        number = input("Введите номер документа: ")
        for document in documents:
            for key, value in document.items():
                print(key, " : ", value, " , ", end=" ")
        # documents[0].update(directories) #?
        # documents[1].update(directories) #?
        # documents[2].update(directories) #?


def command_ads(command):
    if command == "ads":
        shell = input("Введите номер полки: ")
        directories.setdefault(shell)
        return f"Полка добавлена. Текущий перечень полок: {directories.keys()}"  # почему-то не сохраняет полку


def command_d(command):
    if command == "d":
        shell = input("Введите номер полки: ")
        if shell in directories and directories[shell] is None:
            directories.pop(shell)
            return f"Полка удалена. Текущий перечень полок: {directories.keys()}"
        elif shell not in directories:
            return f"Такой полки не существует. Текущий перечень полок: {directories.keys()}"
        else:
            return f"На полке есть документы, удалите их перед удалением полки. Текущий перечень полок: {directories.keys()}"


while True:
    command = input("Введите команду: ")

    if command == "q":
        break
    elif command == "p":
        print(command_p(command))
    elif command == "l":
        print(command_l(command))
    elif command == "s":
        print(command_s(command))
    elif command == "ads":
        print(command_ads(command))
    elif command == "d":
        print(command_d(command))
    else:
        print("Некорректная команда!")
