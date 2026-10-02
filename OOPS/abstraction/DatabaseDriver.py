from abc import ABC,abstractmethod

class DatabaseDriver(ABC):
    @abstractmethod
    def connect(self):
        pass
    @abstractmethod
    def execute(self):
        pass
    @abstractmethod
    def close(self):
        pass
class MySQLDriver(DatabaseDriver):
    def connect(self):
        print("connected to mysql")
    def execute(self):
        print("code executed")
    def close(self):
        print("close the database")
class PostgresDriver(DatabaseDriver):
    def connect(self):
        print("connected to postgres")
    def execute(self):
        print("code executed")
    def close(self):
        print("close the database")
class SQLiteDriver(DatabaseDriver):
    def connect(self):
        print("connected to sqlite")
    def execute(self):
        print("code executed")
    def close(self):
        print("close the database")
l=[MySQLDriver(),PostgresDriver(),SQLiteDriver()]
for i in l:
    i.connect()
    i.execute()
    i.close()