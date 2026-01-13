import paramiko
from paramiko import SSHClient, AutoAddPolicy
import os
from paramiko.ed25519key import Ed25519Key

from pyparsing import (
    Literal,
    SkipTo,
    LineEnd,
    Suppress,
    QuotedString,
    Word,
    alphanums,
    Combine,
    OneOrMore,
    Optional,
    Group,
    restOfLine,
)

# настраиваем подключение (нужно перенести на .env)
host = "dt-v-stg-25.be.rtsl.onl"
port = 2200
username = "qa"
private_key_path = "C:/Users/k.oleynikov/ssh_oleynikov"

# проверяем формат ключа
with open(private_key_path, "r") as f:
    key_content = f.read()
    if "BEGIN OPENSSH PRIVATE KEY" in key_content:
        print("Key is in new OpenSSH format")
    elif "BEGIN RSA PRIVATE KEY" in key_content:
        print("Key is in old PEM format")
    else:
        print("Unknown key format")


def CleanResult(result):
    fail_list = ["\\t", "}", "", "}"]
    temp_result = []
    res = str(result[0]).split(",")

    for i in range(len(res)):
        if (res[i] in fail_list) == False:
            if "\\t" in res[i]:
                temp_result.append(str(res[i]).replace("\\t", ""))
            else:
                temp_result.append(res[i])
    return temp_result


class Nginx:
    def __init__(self):
        # подключение к vm, будет происходить при инициализации объекта nginx
        print("Создание объекта nginx")

        try:
            # создаем ssh клиент
            ssh = SSHClient()
            ssh.set_missing_host_key_policy(AutoAddPolicy())

            if not os.path.exists(private_key_path):
                raise FileNotFoundError(
                    f"Private key file not found: {private_key_path}"
                )

            # подключемся с использованием ключа
            private_key = Ed25519Key.from_private_key_file(private_key_path)
            ssh.connect(
                hostname=host,
                port=port,
                username=username,
                pkey=private_key,
                timeout=10,
            )
            print("Соединение установлено")

        except Exception as e:
            print(f"Error: {e}")

        self.ssh = ssh

    # отправляем переданную str команду, на выходе получаем [str] полученного результата
    def SendCommand(self, command):
        stdin, stdout, stderr = self.ssh.exec_command(command)
        return stdout.read().decode().splitlines()

    # находим все конфиги, на выходе получаем [str] полученного результата
    def FindAllConfigs(self):
        stdin, stdout, stderr = self.ssh.exec_command('find /mnt/nginx -name "*.conf"')
        out = stdout.read().decode().splitlines()
        return out

    # открываем конфиг по domain и domain_id, на выходе получаем [str] полученного результата
    def OpenConfig(self, domain, domain_id):
        stdin, stdout, stderr = self.ssh.exec_command(
            f"cat /mnt/nginx/{domain}_{domain_id}/vhost.conf"
        )
        out = stdout.read().decode().splitlines()

        return out

    # закрываем соединение
    def CloseConnection(self):
        self.ssh.close()
        print("Соединение закрыто")

    def extract_nginx_tag_content(self, config_text, tag_name):
        """
        Извлекает содержимое тега из Nginx-конфига.

         :param config_text: Текст конфига Nginx
         :param tag_name: Имя тега (без угловых скобок)
         :return: Список строк содержимого тега
        """
        # Определяем открывающий и закрывающий теги
        open_tag = Literal(f"# <{tag_name}>").suppress()
        close_tag = Literal(f"# </{tag_name}>").suppress()

        # Пустой тег (например, <Tag/>)
        empty_tag = Literal(f"# <{tag_name}/>").suppress()

        # Содержимое тега (все между открывающим и закрывающим тегом)
        tag_content = SkipTo(close_tag | empty_tag)

        # Полная грамматика для тега
        tag_grammar = (open_tag + tag_content + close_tag) | empty_tag

        # Ищем все вхождения тега
        matches = tag_grammar.searchString(config_text)

        # Возвращаем содержимое (если тег не пустой)
        if matches:
            if isinstance(matches[0], str):
                return CleanResult([matches[0].strip()])
            elif len(matches[0]) > 0:
                return CleanResult(
                    [match.strip() for match in matches[0] if match.strip()]
                )

        return []
