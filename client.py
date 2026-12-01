import socket
import json

from config import SOCKET_PATH, BUFFER_SIZE


# ==========================================
# UNIX SOCKET ACCESS GATE - CLIENT
# ==========================================

class AccessGateClient:

    def __init__(self):
        self.socket_path = SOCKET_PATH

    # --------------------------------------
    # Send request to server
    # --------------------------------------

    def send_request(self, action):

        client = socket.socket(
            socket.AF_UNIX,
            socket.SOCK_STREAM
        )

        try:

            client.connect(self.socket_path)

            request = {
                "action": action
            }

            client.sendall(
                (json.dumps(request) + "\n").encode()
            )

            # Receive complete response
            response_data = b""

            while b"\n" not in response_data:

                chunk = client.recv(BUFFER_SIZE)

                if not chunk:
                    break

                response_data += chunk

            if response_data:

                response = json.loads(
                    response_data.split(b"\n", 1)[0].decode()
                )

                self.display_response(response)

        except ConnectionRefusedError:

            print("\n[ERROR] Server is not running.")

        except FileNotFoundError:

            print("\n[ERROR] Socket file not found.")

        except (
            OSError,
            json.JSONDecodeError
        ) as error:

            print("\n[ERROR]", error)

        finally:

            client.close()

    # --------------------------------------
    # Display server response
    # --------------------------------------

    def display_response(self, response):

        status = response.get("status")
        message = response.get("message")

        print("\n" + "=" * 55)

        if status == "success":

            print("[+] ACCESS GRANTED")
            print("[+] " + str(message))

            # Display logs when requested
            if "logs" in response:

                logs = response.get("logs", [])
                count = response.get("count", len(logs))

                print("\n" + "-" * 55)
                print("             SECURITY ACCESS LOGS")
                print("-" * 55)

                print("Total records retrieved:", count)

                if logs:

                    for number, entry in enumerate(logs, 1):

                        print(f"\n{number}. {entry}")

                else:

                    print("\nNo security logs available.")

                print("\n" + "-" * 55)

        elif status == "denied":

            print("[-] ACCESS DENIED")
            print("[-] " + str(message))

        else:

            print("[!] REQUEST ERROR")
            print("[!] " + str(message))

        print("=" * 55)


# ==========================================
# CLIENT MENU
# ==========================================

def main():

    client = AccessGateClient()

    while True:

        print("\n")
        print("=" * 46)
        print("          UNIX SOCKET ACCESS GATE")
        print("=" * 46)

        print("  1. Read")
        print("  2. Write")
        print("  3. Delete")
        print("  4. View Security Logs")
        print("  5. Exit")

        print("=" * 46)

        choice = input(" Select an option: ").strip()

        actions = {
            "1": "read",
            "2": "write",
            "3": "delete",
            "4": "view_logs"
        }

        if choice in actions:

            client.send_request(actions[choice])

        elif choice == "5":

            print("\nThank you for using Socket Guard!")
            break

        else:

            print("\n[!] Invalid choice. Please try again.")


# ==========================================
# MAIN ENTRY POINT
# ==========================================

if __name__ == "__main__":

    main()