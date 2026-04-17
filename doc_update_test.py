#!/usr/bin/env python3
""" Python script updating documents with latest version and playbook file for CL banner conf """
""" HOW to Use """
""" python doc_update_test.py --file inventories/$EVPN_DEMO_ENV/README.md --search $VERSION_old --replace $VERSION """
""" python doc_update_test.py --file README-test.md --search 5.10.1 --replace 5.11.0 """

import re
import argparse
import sys
import os
import os,subprocess
import json


#defining the replace method
def replace(arg_file, arg_search, arg_replace, flags=0):
    """ Function replaces a specific text in a entire document"""

   #open the file
    fpath = os.path.join(arg_file)
    with open(fpath, "r+") as file:
       #read the file contents
        file_contents = file.readlines()
        text_pattern = re.compile(re.escape(arg_search), flags)
#        find_text = re.findall(re.escape(arg_search), file_contents, flags=re.MULTILINE)
        file.seek(0)
        file.truncate()
        for line in file_contents:
#            if re.findall(text_pattern, line):
            if arg_search in line:
                print(f"{arg_search} : {line}", end='')
                line = line.replace(arg_search, arg_replace)
#                line = text_pattern.sub(arg_replace, line)
                print(f"{arg_replace} : {line}", end='')
            file.write(line)

def modify_topology_file_os(topology_file_path, cl_os):
# Load JSON file
    with open(topology_file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
# Modify only the specific key
    search_os = "cumulus-vx-"
    cl_os = search_os + cl_os
    a = data.get("content")
    b = a.get("nodes")
    for line in b:
         if search_os in b[line]["os"]:
            data["content"]["nodes"][line]["os"] = cl_os
            print(data["content"]["nodes"][line]["os"])
# Write back to file
    with open(topology_file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def main():
        
    parser = argparse.ArgumentParser()
    parser.add_argument('--file', type=str, help="Input filename for text to be replaced")
    parser.add_argument('--search', type=str, help="String to be searched and replaced")
    parser.add_argument('--replace', type=str, help="String to replace")
    parser.add_argument("--dailybuild", type=str, nargs='?', const='', help="daily build number")
    args = parser.parse_args()
    
# Commented out to ignore --dailybuild
#    if args.dailybuild:
#        arg_dailybuild = args.dailybuild
    if args.file:
        arg_file = args.file
    if args.search:
        arg_search = args.search
    if args.replace:
### EXCLUDE DAILYBUILD argument ###
        arg_replace = args.replace
### INCLUDE DAILYBUILD argument ###
#        if args.dailybuild:
#            if ((args.file == "topology.dot") or (args.file == "topology_ext_netq.dot") or (args.file == "topology_test.dot")) and (os.getenv('AIR_ENV') == "INTERNAL"):
#                arg_replace = args.replace + "." + args.dailybuild
#            else:
#                arg_replace = args.replace
#        else:     
#            arg_replace = args.replace

### README Files ###
#  cumulus-linux-5101/
        filename = os.path.basename(arg_file)
        if filename in ("README.md", "README_AIR.md", "README-test.md"):
            #### First Pass ###
            #replace(arg_file, arg_search, arg_replace)
            #arg_search = re.sub('\.', '', arg_search)
            #arg_search = arg_search[:-1]
            #arg_search = "cumulus-linux-" + arg_search + "/"
            #arg_replace = re.sub('\.', '', arg_replace)
            #arg_replace = arg_replace[:-1]
            #arg_replace = "cumulus-linux-" + arg_replace + "/"
            #### Second Pass ###
            #replace(arg_file, arg_search, arg_replace)

            replace(arg_file, arg_search, arg_replace)
            search2 = "cumulus-linux-" + re.sub(r"\.", "", arg_search)[:-1] + "/"
            replace2 = "cumulus-linux-" + re.sub(r"\.", "", arg_replace)[:-1] + "/"
            replace(arg_file, search2, replace2)
        elif filename.lower().endswith(".json"):
            #modify_topology_file_os(arg_file, arg_replace)
        else:
            replace(arg_file, arg_search, arg_replace)

#    replace(arg_file, arg_search, arg_replace)




if __name__ == '__main__':
    main()

