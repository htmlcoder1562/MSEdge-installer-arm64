import os, getpass, subprocess

if input("Uninstall? (y/N): ").lower()!="y":
    print("Will not uninstall.")
    exit()
print("Uninstalling. Do not cancel!")
print("Collecting data...")
try:
    with open(f"/home/{getpass.getuser()}/.local/share/applications/MicrosoftEdge.desktop", "r") as file:
        install_path=file.read().split("Exec=")[1].split("\n")[0]
except FileNotFoundError:
    print("Microsoft Edge is not installed. Exiting.")
    exit()
try:
    with open("/usr/bin/microsoft-edge", "r") as file:
        terminal_command=True
except FileNotFoundError:
    terminal_command=False
print("Removing desktop file")
os.remove(f"/home/{getpass.getuser()}/.local/share/applications/MicrosoftEdge.desktop")
print("Removing Edge")
subprocess.run(["rm", f"/home/{getpass.getuser()}/.MicrosoftEdge", "-r"])
if terminal_command:
    print("Removing terminal command. (Admin required)")
    subprocess.run(["sudo", "rm", "/usr/bin/microsoft-edge"])
print("Removed.")