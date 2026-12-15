import os, subprocess, getpass
from sys import argv
DESKTOP_FILE=f"/home/{getpass.getuser()}/.local/share/applications/MicrosoftEdge.desktop"
SETUP_PATH=os.getcwd()
edge_icon="https://edgestatic.azureedge.net/shared/cms/lrs1c69a1j/section-images/2c3f3c46bd764335beec466a0acfde0e-png-w639.avif"
edge_icon_save="2c3f3c46bd764335beec466a0acfde0e-png-w639.avif"

def install(file: str):
    install_path=f"/home/{getpass.getuser()}/.MicrosoftEdge"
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
    subprocess.run(["wget", edge_icon])
    subprocess.run(["mv", edge_icon_save, install_path+"/icon.png"])
    try:
        with open(install_path+"/icon.png", "r"):
            icon_autoinstalled=True
    except FileNotFoundError:
        icon_autoinstalled=False
    if not icon_autoinstalled:
        print("Icon didn't download. Manual action required.")
        icon_path=input("Please provide a path to the Microsoft Edge icon (leave blank for none): ")
    else:
        icon_path=""
    if install_path.endswith("/"):
        install_path=install_path.rstrip("/")
    if icon_path!="" and icon_autoinstalled==False:
        subprocess.run(["cp", icon_path, install_path+"/icon.png"])
    print("Creating menu button")
    subprocess.run(["touch", DESKTOP_FILE])
    with open(DESKTOP_FILE, "w") as file:
        file.write(f'''
[Desktop Entry]
Name=Microsoft Edge
Comment=Search the web
Exec={install_path}/data/usr/bin/microsoft-edge-stable
{(f"Icon={install_path+"/icon.png"}" if icon_path!="" or icon_autoinstalled==True else "")}
Terminal=false
Type=Application
Categories=Network;WebBrowser;
StartupNotify=true
''')

print("Microsoft Edge installer\n")
print("Please provide a path to the Microsoft Edge x86_64 .deb file.")
print("Go to microsoft.com/edge to download it.")
file=input("Microsoft Edge .deb file: ")
print(f"Installing Edge from file {file}")
install(file)
