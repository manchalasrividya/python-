from abc import ABC,abstractmethod

class RobotCommand(ABC):
    @abstractmethod
    def execute(self):
        pass
    @abstractmethod
    def undo(self):
        pass
class PickCommand(RobotCommand):
    def execute(self):
        print("robot code executed ")
    def undo(self):
        print("code got undo")
class PlaceCommand(RobotCommand):
    def execute(self):
        print("robot code executed ")
    def undo(self):
        print("code got undo")
class MoveCommond(RobotCommand):
    def execute(self):
        print("robot code executed ")
    def undo(self):
        print("code got undo")
l=[PickCommand(),PickCommand(),MoveCommond()]
for i in l:
    i.execute()
    i.undo()
