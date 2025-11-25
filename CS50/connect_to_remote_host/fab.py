from fabric import Connection, Config

password = 'mm001'

config = Config(overrides={'sudo': {'password': password}})
conn = Connection("192.168.4.182", user="root", config=config)

conn.run("ls -la")