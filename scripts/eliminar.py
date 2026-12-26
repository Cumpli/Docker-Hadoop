from snakebite.client import Client

client = Client('localhost', 9000)
for x in client.delete(['/user/root/data_copia.txt']):
    print x
for x in client.delete(['/user/root/prueba'], recurse=True):
    print x
