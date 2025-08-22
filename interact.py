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

    workshop_deployer = boa.load_partial("workshop_contract.vy")
    workshop_contract = workshop_deployer.at(os.getenv("CONTRACT_ADDRESS"))

    print(f"The initial value of my_bool is: {workshop_contract.get_bool()}")
    
    new_bool = bool(input("Enter the value of bool you want to store: "))
    print("Updating value of bool")
    workshop_contract.set_bool(new_bool)
    print(f"The updated value of my_bool is: {workshop_contract.get_bool()}")


def key_decrypt() -> str:
    with open(".keystore.json", "r") as fp:
        encrypted_account = fp.read()
        password = getpass.getpass("Enter your password: ")
        return Account.decrypt(encrypted_account, password)


if __name__ == "__main__":
    main()