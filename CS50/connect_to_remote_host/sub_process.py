import subprocess

# Set the SSH parameters
hostname = 'your_remote_host'
port = 22  # default SSH port
username = 'your_username'
private_key_path = '/path/to/your/private/key'
remote_directory = '/path/to/remote/directory'  # Replace with the desired directory

# Command to list contents of the directory
list_command = f'ssh -i {private_key_path} -p {port} {username}@{hostname} "cd {remote_directory} && ls -l"'

# Run the list command using subprocess
list_result = subprocess.run(list_command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

# Print the output of the list command
print(list_result.stdout)

# Extract the directory name from the output
directory_name = None
for line in list_result.stdout.split('\n'):
    if line.strip().endswith('testing'):
        directory_name = line.split()[-1]

# Change into the found directory
if directory_name:
    # Command to change into the directory and list its contents
    cd_command = f'ssh -i {private_key_path} -p {port} {username}@{hostname} "cd {remote_directory}/{directory_name} && pwd && ls -l"'
    
    # Run the cd command using subprocess
    cd_result = subprocess.run(cd_command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    
    # Print the output of the cd command
    print(cd_result.stdout)
