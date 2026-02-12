from process import Process
from CPU import CPU

def clocktick(CPU):
    CPU.execute()

p1 = Process(pid=1, priority=3, size=50)


cpu = CPU()


cpu.load(p1)


clocktick(cpu)
clocktick(cpu)
clocktick(cpu)

print("Program Counter:", cpu.getExecProcess().program_counter)