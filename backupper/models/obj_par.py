import json

class Par:

    def __init__(self, obj_type):
        self.obj_type = obj_type

    def to_json(self):
        return self.__dict__
        #return json.dumps(self.__dict__)

    def get_backup(self):
        print(f"Backup {self.obj_type} eseguito")


# classe Ignition
class IgnitionPar(Par):

    obj_type = 'ignition'

    def __init__(self, api_token):  
        super().__init__(IgnitionPar.obj_type)      
        self.api_token = api_token

        
# classe Postgres
class PostgresPar(Par):

    obj_type = 'postgres'

    def __init__(self, ip_address, username, password, port, db_name):
        super().__init__(PostgresPar.obj_type)
        self.ip_address = ip_address
        self.username = username
        self.password = password
        self.post = port
        self.db_name = db_name


a = PostgresPar(ip_address='10.10.10.10', username='pippo', password='pluto', port=1234, db_name='ciccio')

print(a.to_json())
