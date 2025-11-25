import paramiko


class AutomomationScript:
    def create_connection_and_execute_commands(self):
        hostname = '192.168.35.130'
        port = 22
        username = 'root'
        password = 'abc123'

        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname, port, username, password)

        # command = "cd .android && adb -s 75d2e2fe shell && cd data/ExternalModules/logs && ls"
        command = "pwd"
        stdin, stdout, stderr = ssh.exec_command(command)

        output = stdout.read().decode()
        print(output)

        ssh.close()


obj1 = AutomomationScript()
obj1.create_connection_and_execute_commands()
