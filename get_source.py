from provecho import toml_dict
from provecho import APP_NAME, APP_VARIANT, PATH_TO_APP
import os


os.system("mkdir -p apps/"+APP_NAME+"/slurm_results")

shfile = open(PATH_TO_APP+'/scripts/getsource.sh', 'w')

lines = []

lines.append("#!/bin/bash" + "\n")
lines.append("APP_NAME=" + APP_NAME + "\n")

if ((toml_dict["metadata"]["src_location"]).startswith("http")):
    lines.append("REPOSRC="+ toml_dict["metadata"]["src_location"] + "\n")
    lines.append("git clone $REPOSRC apps/$APP_NAME/source_code")

else:
    lines.append("cp -r " + toml_dict["metadata"]["src_location"] + " apps/"+APP_NAME+"/source_code" + "\n")

shfile.writelines(lines)
shfile.close()

os.system("chmod +x " + PATH_TO_APP + "/scripts/getsource.sh")
