from exporters import Exporter

NAME = "Anton Romaniuk"
GROUP = "IT-32"


def main():
    print(f"{NAME}, {GROUP}")
    try:
        Exporter()
    except TypeError as error:
        print("error:", error)


if __name__ == "__main__":
    main()