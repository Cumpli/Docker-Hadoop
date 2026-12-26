from snakebite.client import Client

client = Client('localhost', 9000)
for fichero in client.cat(['/user/root/data.txt']):
    for trozo in fichero:
        print trozo
