from abc import ABC,abstractmethod

class MLModel(ABC):
    @abstractmethod
    def train(self,data):
        pass
    @abstractmethod
    def predit(self,x):
        pass
    @abstractmethod
    def evalute(self,test_set):
        pass
class LinearRegressionModel(MLModel):
    def train(self,data):
        pass
    @abstractmethod
    def predit(self,x):
        pass
    @abstractmethod
    def evalute(self,test_set):
        pass
class DecisionTreeModel(MLModel):
    def train(self,data):
        pass
    @abstractmethod
    def predit(self,x):
        pass
    @abstractmethod
    def evalute(self,test_set):
        pass
