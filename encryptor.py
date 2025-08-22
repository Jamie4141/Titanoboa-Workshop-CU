from pathlib import Path
import json
import getpass
from eth_account import Account

KEYSTORE_PATH = Path(".keystore.json")

def main():
    my_account = Account.from_key(getpass.getpass("Enter your private key: "))
    password = getpass.getpass("Enter a password: ")
    encrypted_account = my_account.encrypt(password)

    with open(KEYSTORE_PATH, "w") as fp:
        json.dump(encrypted_account, fp)


if __name__ == "__main__":
    main()