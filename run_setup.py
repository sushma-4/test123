from provecho import toml_dict
from provecho import APP_NAME, APP_VARIANT, PATH_TO_APP
import os

slurm_template = '''\
#!/bin/bash

#SBATCH -p {partition}
#SBATCH -t {time}
#SBATCH -N {nodes}           # Number of nodes.
#SBATCH -J {job_name}
#SBATCH -o {job_output}

#run
'''.format(partition =  toml_dict["run"]["partition"],
time =  toml_dict["run"]["time"],
nodes =  toml_dict["run"]["nodes"],
job_name = APP_NAME,
job_output = PATH_TO_APP + "/slurm_results/" + APP_NAME +".out")


shfile = open(PATH_TO_APP+'/scripts/run.sh', 'w')

lines = []

lines.append(slurm_template)
lines.append("source "+PATH_TO_APP + "/scripts/setupenv.sh" + "\n")
lines.append("cd " + PATH_TO_APP + toml_dict["run"]["path2executable"] + "\n")

for command in toml_dict["run"]["commands"]:
    lines.append(command + "\n")

shfile.writelines(lines)

shfile.close()
