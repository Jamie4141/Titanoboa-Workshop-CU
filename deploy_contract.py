import boa
from dotenv import load_dotenv
import os
from boa.network import NetworkEnv, EthereumRPC
from eth_account import Account
import getpass

load_dotenv()


def main():
    rpc = os.getenv("RPC_URL")
    env = NetworkEnv(EthereumRPC(rpc))
    boa.set_env(env)

    my_account = Account.from_key(key_decrypt())
    boa.env.add_account(my_account, force_eoa=True)

    workshop_contract = boa.load("workshop_contract.vy")

def key_decrypt() -> str:
    with open(".keystore.json", "r") as fp:
        encrypted_account = fp.read()
        password = getpass.getpass("Enter your password: ")
        return Account.decrypt(encrypted_account, password)

if __name__ == "__main__":
    main()