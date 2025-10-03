import os
import subprocess
import sys

# List of packages you want to install
packages = [
    "bcrypt",
    "colour",
    "customtkinter",
    "darkdetect",
    "LiveWires",
    "packaging",
    "pi",
    "pygame",
    "pygame-ce",
    "pygame_gui",
    "python-i18n",
    "tk",
    "pillow",
]

req_count = len(packages)
installed_list = []
lines = []

# Function to install a single package
def install_package(package_name):
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--force-reinstall", package_name])
        print(f"{package_name} installed successfully!")
        installed_list.append(package_name)
    except subprocess.CalledProcessError as e:
        print(f"Error installing {package_name}: {e}")

ftemp = open("data/installed.txt", "a")
ftemp.close()

# Check already installed packages
with open("data/installed.txt", "r+") as f:
    if os.stat("data/installed.txt").st_size > 0:
        lines = f.read().split("\n")
        for item in lines:
            if item in packages:
                packages.remove(item)

# Install packages that remain in the packages list
if len(packages) > 0:
    if __name__ == "__main__":
        for package in packages:
            install_package(package)

        with open("data/installed.txt", "a") as f:
            for item in installed_list:
                f.write(item + "\n")

if(len(lines) + len(installed_list) >= req_count):
    abs_main_path = os.path.abspath("data/main.py")
    abs_python_path = os.path.abspath(sys.executable)
    os.chdir('data')

    subprocess.Popen([abs_python_path, abs_main_path])
else:
    print("Packages could not be installed.")

