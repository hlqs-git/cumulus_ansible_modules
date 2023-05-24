#!/bin/bash
#
# This runs as root. Users use the system as cumulus
# mind your chmods and chowns for things you want user cumulus to use
#
# clone test drive automation repo for on demand test drives
rm -rf /home/ubuntu/cumulus_ansible_modules
git clone https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules.git /home/ubuntu/cumulus_ansible_modules
chown -R ubuntu:ubuntu /home/ubuntu/cumulus_ansible_modules
chown -R ubuntu:ubuntu /home/ubuntu/.ansible/
cd /home/ubuntu/cumulus_ansible_modules
git checkout dci_labs
mv .screen* ../
cd ..

# add some ansible ssh convenience settings so ad hoc ansible works easily
sudo chmod -R 755 /etc/ansible/*
sudo bash -c 'cat <<EOT > /etc/ansible/ansible.cfg

[defaults]
roles_path = ./roles
host_key_checking = False
pipelining = True
forks = 50
deprecation_warnings = False
jinja2_extensions = jinja2.ext.do
force_handlers = True
retry_files_enabled = False
transport = paramiko
ansible_managed = # Ansible Managed File
# Time the task execution
callback_whitelist = profile_tasks
# Use the YAML callback plugin.
stdout_callback = yaml
# Use the stdout_callback when running ad-hoc commands.
# bin_ansible_callbacks = True
interpreter_python = auto_silent
#strategy = free
allow_world_readable_tmpfiles = True

[ssh_connection]
ssh_args = -o ControlMaster=auto -o ControlPersist=60s -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null

EOT'


# disable ssh key checking
cat <<EOT > /home/ubuntu/.ssh/config
Host *
    StrictHostKeyChecking no
EOT
sudo chown -R ubuntu:ubuntu /home/ubuntu/.ssh

#apt update -qy
#apt install -qy ntp

# Need gitlab-runner now that we're on ubuntu
#apt install gitlab-runner -y

# Update ansible hosts to connect to servers
echo '
[Unknown:vars]
ansible_user=ubuntu
ansible_become_pass=nvidia
ansible_ssh_pass=nvidia' | sudo tee --append /etc/ansible/hosts


cat <<EOT > server_setup.yaml

---
# Setup server packages, initial configs etc

- hosts: server01,server02,server03,server04
  gather_facts: no
  tasks:
    - name: install traceroute package
      become: yes
      apt:
        name: traceroute
        state: present

- hosts: server01,server02,server03,server04
  gather_facts: no
  tasks:
    - name: install net-tools package
      become: yes
      apt:
        name: net-tools
        state: present


EOT

chmod 755 server_setup.yaml

ansible-playbook server_setup.yaml

