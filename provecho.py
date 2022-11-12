#!/usr/bin/env python3

import argparse
import sys
import tomli
import os

parser = argparse.ArgumentParser(description='~~~~~~~~~~~~~~~~~~~~~ Welcome to the Xe Automation System ~~~~~~~~~~~~~~~~~~~~~')
       
parser.add_argument('--app', help='Name of the application')
parser.add_argument('--variant', help='Variant to run the application')

if len(sys.argv)==1:
    parser.print_help(sys.stderr)
    sys.exit(1)

try:
    args = parser.parse_args()

except:
    parser.print_help()
    sys.exit(0)

APP_NAME = args.app
APP_VARIANT = args.variant
PATH_TO_APP = "apps/"+APP_NAME

try:
    config_file = PATH_TO_APP + "/scripts/config.toml"
    with open(config_file, "rb") as f:
        toml_dict = tomli.load(f)
        #print(toml_dict)

except tomli.TOMLDecodeError:
    print("Errors in Configuration file. Loading unsuccessful")
    sys.exit(0)

except (OSError, IOError) as e:
    print(e)

if __name__ == "__main__":

    import get_source
    os.system(PATH_TO_APP+"/scripts/getsource.sh")

    
    import setup_env
    #os.system(PATH_TO_APP+"/scripts/setupenv.sh")
    
    
    import build
    os.system(PATH_TO_APP+"/scripts/build.sh")
    
    
    import run_setup
    os.system("sbatch " + PATH_TO_APP+"/scripts/run.sh")
    

        








