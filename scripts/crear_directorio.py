from snakebite.client import Client

client = Client('localhost', 9000)
for x in client.mkdir(['/user/root/prueba/sub'], create_parent=True):
    print x
