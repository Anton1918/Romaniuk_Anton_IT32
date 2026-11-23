from task3 import Wallet as BaseWallet

NAME = "Anton Romaniuk"
GROUP = "IT-32"


class Wallet(BaseWallet):

    def __del__(self):
        print(f"wallet of {self.owner} deleted")


final_wallet = None


def main():
    global final_wallet
    print(f"{NAME}, {GROUP}")

    print("--- case 1: del wallet")
    wallet = Wallet("Anton Romaniuk", 1000)
    del wallet
    print("after del wallet")

    print("--- case 2: other = wallet, then del wallet")
    wallet = Wallet("Anton Romaniuk", 2000)
    other = wallet
    del wallet
    print("after del wallet (the object is still referenced by 'other')")
    del other
    print("after del other (the last reference is removed)")

    print("--- case 3: end of the program")
    final_wallet = Wallet("Anton Romaniuk", 3000)
    print("end of main(), final_wallet is still alive")


if __name__ == "__main__":
    main()
    print("end of program")