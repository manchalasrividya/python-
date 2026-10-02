from abc import ABC,abstractmethod

class ReportGenerator(ABC):
    @abstractmethod
    def load_data(self):
        pass
    @abstractmethod
    def process(self):
        pass
    @abstractmethod
    def export(self):
        pass
class PDFRepot(ReportGenerator):
    def load_data(self):
        print("data loaded ")
    def process(self):
        print("data processed")
    def export(self):
        print("data exported ")
class ExcelReport(ReportGenerator):
    def load_data(self):
        print("data loaded ")
    def process(self):
        print("data processed")
    def export(self):
        print("data exported ")

l=[PDFRepot(),ExcelReport()]
for i in l:
    i.process()
    i.load_data()
    i.export()
