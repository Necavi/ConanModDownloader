import os
import re
import glob
import shlex
import subprocess
import configparser

conan_id = 440900

basepath = os.path.abspath(os.path.dirname(__file__))
configpath = os.path.join(basepath, "ConanSandbox/Saved/Config/LinuxServer")
modpath = os.path.join(basepath, "ConanSandbox/Mods")

config = configparser.ConfigParser()
config.read(os.path.join(configpath, "ServerSettings.ini"))

mods = re.findall("([0-9]+)", config["ServerSettings"]["ServerModList"])


with open(os.path.join(modpath, "modlist.txt"), "w") as modlistfile:
    for mod in mods:
        subprocess.run(shlex.split(f"{os.path.expanduser("~/.local/share/Steam/steamcmd/steamcmd.sh")} +force_install_dir {modpath} +login anonymous +workshop_download_item {conan_id} {mod} +quit"))
        for pakfile in glob.glob(os.path.join(modpath, f"steamapps/workshop/content/{conan_id}/{mod}/*.pak")):
            modlistfile.write(f"{pakfile}\n")
