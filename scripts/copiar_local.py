from snakebite.client import Client

client = Client('localhost', 9000)
for x in client.copyToLocal(['/user/root/data.txt'], '/root/data_copia.txt'):
    print x
