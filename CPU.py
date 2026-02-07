from process import Process

class CPU:
    def __init__(self):
        self.process = None
    def load(self,process):
        self.process= process
    def unload(self,process):
        self.process=None
    def execute(self,program_counter):
        if program_counter is not None:
            self.program_counter+1  
    def getExecProcess(self):
        return self.process

            

        