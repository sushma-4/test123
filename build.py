from provecho import toml_dict
from provecho import APP_NAME, APP_VARIANT, PATH_TO_APP
import os

shfile = open(PATH_TO_APP+'/scripts/build.sh', 'w')

lines = []

lines.append("#!/bin/bash" + "\n")
lines.append("source "+PATH_TO_APP+"/scripts/setupenv.sh" + "\n")
lines.append("cd apps/" + APP_NAME + "/source_code" + "\n")

for command in toml_dict["build"]["commands"]:
    lines.append(command + "\n")

shfile.writelines(lines)

shfile.close()

os.system("chmod +x " + PATH_TO_APP + "/scripts/build.sh")
