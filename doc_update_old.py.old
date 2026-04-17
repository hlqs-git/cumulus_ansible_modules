#!/usr/bin/env python3
""" Python script updating documents with latest version and playbook file for CL banner conf"""

import re
import argparse
import sys
import os
import git
from git import Repo
import os,subprocess

"""
import os
import sys
import fileinput

textToSearch1 = "5.6"
textToSearch2 = "-56"
textToReplace = "5.7"
print("File to perform Search-Replace on:")
print("########################")
fileToSearch1 = 'inventories/evpn_symmetric/README AIR.md'
fileToSearch2 = 'inventories/evpn_symmetric/README.md'
fileToSearch3 = 'inventories/evpn_symmetric/group_vars/common.yml'
fileSAVE = 'inventories/evpn_symmetric/README-test.md'
##tempFile = open(fileToSearch2, 'r+')

#for line in fileinput.input(fileToSearch2):
#    if textToSearch in line:
#        print(f'Match Found: {line}')
#    else:
#        print(f'Match NOT Found: {textToReplace}')
#    tempFile.write(line.replace(textToSearch, textToReplace))
#tempFile.close()
print("########################")
# Read in the file
with open(fileToSearch2, 'r') as file:
    filedata = file.readlines()
#    print(filedata)
    for line in filedata:
#        if textToSearch1 in line:
#            print(f'Match Found: {line}')
        if textToSearch2 in line:
            print(f'Match Found: {line}')

# Replace the target string
#filedata = filedata.replace('abcd', 'ram')

# Write the file out again
with open(fileSAVE, 'w') as file:
    file.write(filedata)
print("########################")

"""
#defining the replace method
def replace(filePath, text, subs, flags=0):
    """ Function replaces a specific text in a entire document"""

   #open the file
    with open(filePath, "r+") as file:
       #read the file contents
        file_contents = file.read()
        text_pattern = re.compile(re.escape(text), flags)
        file_contents = text_pattern.sub(subs, file_contents)
        print(file_contents)
        file.seek(0)
        file.truncate()
        file.write(file_contents)

#HOME = os.environ["HOME"]
HOME = "/builds/berkink"
evpn_demo_env = os.getenv('EVPN_DEMO_ENV')
CL_Version = os.getenv('VERSION')
CL_Version_old = os.getenv('VERSION_old')
GIT = "git --git-dir=$PWD/.git"
GIT_DIR = '~/cumulus_ansible_modules/.git'
GIT_WORK_TREE = '~/'
Git_user = os.getenv('GIT_USER')
Git_token = os.getenv('GIT_TOKEN')
repo_clone_url = f"https://{Git_user}:${Git_token}@gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules.git"
local_repo = f"{HOME}/cumulus_ansible_modules"
branch_name = f"evpn_demo_nvue_{CL_Version}"
branch_name_old = f"evpn_demo_nvue_{CL_Version_old}"
Commit_comment = f"added {branch_name} branch"

file1 = f"{local_repo}/inventories/{evpn_demo_env}/README.md"
file2 = f"{local_repo}/inventories/{evpn_demo_env}/group_vars/all/common.yml"
file3 = f"{local_repo}/inventories/{evpn_demo_env}/README_AIR.md"
DOT_file = f"{local_repo}/topology.dot"
DOT_file_ext = f"{local_repo}/topology_ext_netq.dot"

in1 = f"{CL_Version_old}"
out1 = f"{CL_Version}"
in1_dot = f"{CL_Version_old}"
out1_dot_external = f"{CL_Version}"
out1_dot_internal = f"{CL_Version}.0009"
CL_Version_old1=CL_Version_old.replace(".","")
in2 = f"-{CL_Version_old1}"
CL_Version1=CL_Version.replace(".","")
out2 = f"-{CL_Version1}"





#git clone https://$GIT_USER:$GIT_TOKEN@gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules.git
#cd cumulus_ansible_modules
#git checkout evpn_demo_nvue_5.x

def main():
        
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=str, help="Input filename for text to be replaced")

    parser.add_argument(
        "-o", "--output", type=Path, help="Path to the output HTML file", default=Path.cwd() / "merged.html"
    )
    
    parser.add_argument("--search", type=str, help="String to be searched and replaced")
    parser.add_argument("--replace", type=str, help="String to replace")
    args = parser.parse_args()
    if args.file:
        arg_file = args.file
    if args.search:
        arg_search = args.search
    if args.replace:
        arg_replace = args.replace

    replace(arg_file,args.search,arg_replace)
  
#    repo = git.Repo.clone_from(repo_clone_url, local_repo)
#    repo = git.Repo(local_repo)
    print(Git_user)
    print(Git_token)
    print(CL_Version)
    #calling the replace method
    #replace(file1, in1, out1)
    #replace(file1, in2, out2)
    #replace(file2, in1, out1)
    #replace(file3, in1, out1)
    #replace(file3, in2, out2)
#    if (os.getenv('AIR_ENV') == "EXTERNAL") or (os.getenv('AIR_ENV') == "INTERNAL"):
#        AIR_URL_PATH_check = os.getenv('AIR_ENV')
#        if AIR_URL_PATH_check == "EXTERNAL":
#            replace(DOT_file, in1_dot, out1_dot_external)
#            replace(DOT_file_ext, in1_dot, out1_dot_external)
#            print("EXTERNAL AIR")
#        if AIR_URL_PATH_check == "INTERNAL":
#            replace(DOT_file, in1_dot, out1_dot_internal)
#            replace(DOT_file_ext, in1_dot, out1_dot_internal)
#            print("INTERNAL AIR")

#    else:
#        print("Wrong AIR_ENV variable has been provided, fall back to EXTERNAL environment")
#        replace(DOT_file, in1_dot, out1_dot_external)
#        replace(DOT_file_ext, in1_dot, out1_dot_external)
#        print("EXTERNAL AIR")


#    subprocess.run(["git", "clone", repo_clone_url, local_repo])
#    subprocess.run(["ls", local_repo])


#    m_env = os.environ
#    BRANCH = "master"
#    My_repo = "https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules.git"
#    check_branch = subprocess.Popen("git", "ls-remote", "--exit-code", "--heads", "origin", "evpn_demo_nvue_5.9", ">/dev/null", "2>&1", cwd=local_repo, stdout=subprocess.PIPE, text=True, shell=True)
#    _check_branch = f'git ls-remote --exit-code --heads origin evpn_demo_nvue_5.9 >/dev/null 2>&1'
#    check_branch = subprocess.Popen(_check_branch, cwd=local_repo, text=True, shell=True, stdout=subprocess.PIPE)
#    if subprocess.call(["git", "ls-remote", "--exit-code", "--heads", f"{My_repo}", f"{BRANCH}", ">/dev/null 2>&1"], text=True, stdout=subprocess.PIPE):
#    abc_test = subprocess.Popen("git", "ls-remote", "--exit-code", "--heads", f"{My_repo}", f"{BRANCH}", ">/dev/null 2>&1", stdout=subprocess.PIPE, text=True)
#    if abc_test:
#        print("OK")
#    else:
#        print("Not OK")
#        subprocess.Popen("echo $?", stdin=abc_test.stdout, text=True)
#    set_env_var = subprocess.Popen('EXIT_CODE = ', stdin=check_branch.stdout, stdout=subprocess.PIPE, text=True)                                 
#    output, error = check_branch.communicate()

#    print(output)
#    print(error)                                 
                                     
#    m_env['a'] = "test"
#    _c = 'if [ "$a" = "test" ]; then echo $a; fi'
#    print(subprocess.Popen(_c, shell=True, stdout=subprocess.PIPE).stdout.read().decode('utf-8'))

#    with repo.config_writer() as git_config:
#        git_config.set_value('user', 'email', 'berkinkartal@gmail.com')
#        git_config.set_value('user', 'name', 'berkinkartal')

#    for ref in repo.references:
#        if branch_name == ref.name:
#            print(f"Git branch 'evpn_demo_nvue_{CL_Version}' exists in the remote repository")
#            repo.git.checkout(branch_name)
#        else:
#            print(f"Git branch 'evpn_demo_nvue_{CL_Version}' does NOT exist in the remote repository")
#            repo.git.branch(branch_name)
#            repo.git.checkout(branch_name, branch_name_old)
#            #calling the replace method
#            replace(file1, in1, out1)
#            replace(file1, in2, out2)
#            replace(file2, in1, out1)
#            replace(file3, in1, out1)
#            replace(file3, in2, out2)
#            replace(DOT_file, in1, out1)
#            replace(DOT_file_ext, in1, out1)
#            print(file1)
#            # write to file in working directory
#    #        repo.index.add([file1])
#    #        repo.git.add([file1])

#            repo.index.add(file1)
#            repo.index.commit('Initial commit.')
#    #        repo.git.add(all=True)
#    #        commit = repo.index.commit(Commit_comment)
#    #        repo.git.commit('-m', '"update_docs"')
#    #        repo.git.push()
#            print(Git_token)
#            repo.git.push('-o ci.skip', '--set-upstream', 'origin', branch_name)


if __name__ == '__main__':
    main()


#  git checkout -b 'evpn_demo_nvue_$CL_Version' 'evpn_demo_nvue_$CL_Version_old'
#  git config --global user.name $Git_user
#  git config --global user.email $Git_user@gmail.com
  
#  git add .
#  git commit -m "updated docs to $CL_Version" # --allow-empty
#  git push -o ci.skip -u origin 'evpn_demo_nvue_$CL_Version'



