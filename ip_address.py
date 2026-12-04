
import ipaddress

def analyze_ip(ip):

    try:
        address = ipaddress.ip_address(ip)

        print("\n--- IP Address Analysis ---")
        print("IP Address:", address)
        print("IP Version:", address.version)

        if address.is_private:
            print("Type: Private IP")

        elif address.is_global:
            print("Type: Public IP")

        else:
            print("Type: Special-purpose IP")

        print("Loopback:", address.is_loopback)
        print("Multicast:", address.is_multicast)
        print("Status: Valid IP")

    except ValueError:
        print("\nInvalid IP Address!")


def main():

    print("==============================")
    print("     IP ADDRESS ANALYZER")
    print("==============================")

    while True:

        print("\n1. Analyze IP")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            ip = input("Enter IP Address: ").strip()
            analyze_ip(ip)

        elif choice == "2":

            print("Exiting program...")
            break

        else:
            print("Invalid choice! Try again.")


main()
