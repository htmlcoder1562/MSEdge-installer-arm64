import os, subprocess, getpass
from sys import argv
DESKTOP_FILE=f"/home/{getpass.getuser()}/.local/share/applications/MicrosoftEdge.desktop"
SETUP_PATH=os.getcwd()

def install(file: str):
    install_path=f"/home/{getpass.getuser()}/.MicrosoftEdge"
    print("Will install under "+install_path)
    input("Press Enter to continue.")
    print("Installing.")
    print("Extracting file")
    os.mkdir(install_path)
    subprocess.run(["cp", file, install_path])
    file=file.split("/")
    file=file[len(file)-1]
    os.chdir(install_path)
    subprocess.run(["7z", "x", file])
    os.remove(file)
    print("Extracting internal files")
    print(" - control.tar.xz")
    os.mkdir("control")
    subprocess.run(["mv", "control.tar.xz", "control"])
    os.chdir("control")
    subprocess.run(["7z", "x", "control.tar.xz"])
    os.remove("control.tar.xz")
    subprocess.run(["7z", "x", "control.tar"])
    os.remove("control.tar")
    os.chdir("..")
    print(" - data.tar.xz")
    os.mkdir("data")
    subprocess.run(["mv", "data.tar.xz", "data"])
    os.chdir("data")
    subprocess.run(["7z", "x", "data.tar.xz"])
    os.remove("data.tar.xz")
    subprocess.run(["7z", "x", "data.tar"])
    os.remove("data.tar")
    print("Finished extracting.")
    icon_path=input("Please provide a path to the Microsoft Edge icon (leave blank for none): ")
    if install_path.endswith("/"):
        install_path=install_path.rstrip("/")
    if icon_path!="":
        subprocess.run(["cp", icon_path, install_path+"/icon.png"])
    print("Creating menu button")
    subprocess.run(["touch", DESKTOP_FILE])
    with open(DESKTOP_FILE, "w") as file:
        file.write(f'''
[Desktop Entry]
Name=Microsoft Edge
Comment=Search the web
Exec={install_path}/data/usr/bin/microsoft-edge-stable
{(f"Icon={install_path+"/icon.png"}" if icon_path!="" else "")}
Terminal=false
Type=Application
Categories=Network;WebBrowser;
StartupNotify=true
''')
    os.chdir(SETUP_PATH)
    if input("Add terminal command? (Y/n): ").lower()!="n":
        print("Admin access required to copy file.")
        subprocess.run(["sudo", "cp", "./terminal-command/dist/microsoft-edge", "/usr/bin/"])
        print("File copied. Run microsoft-edge to use it.")
    print("Installation finished!")
    

print("Microsoft Edge installer\n")
if len(argv)>1:
    if argv[1]=="install":
        file=argv[1]
        if input(f"Install Microsoft Edge from file {file}? ").lower()=="y":
            install(file)
        else:
            print("Exiting.")
    else:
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
else:
    print("Error: Please run msedge-installer path/to/x64/.deb/file")