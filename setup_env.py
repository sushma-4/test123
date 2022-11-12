from provecho import toml_dict
from provecho import APP_NAME, APP_VARIANT, PATH_TO_APP
import os
import subprocess

shfile = open(PATH_TO_APP+'/scripts/setupenv.sh', 'w')

lines = []
lines.append("#!/bin/bash" + "\n")

if(toml_dict["environment"]["compiler"] == "nvcc"):
    lines.append("source /etc/profile.d/modules.sh" + "\n")
    lines.append("module load nvidia/cuda-11.7" + "\n")
    #lines.append("nvcc --version")

if(toml_dict["environment"]["compiler"] == "pvc"):
    lines.append("source /opt/intel/oneapi/setvars.sh" + "\n")
    lines.append("source /opt/intel/oneapi/PVC_setup.sh" + "\n")

shfile.writelines(lines)

shfile.close()

os.system("chmod +x " + PATH_TO_APP + "/scripts/setupenv.sh")

   
   