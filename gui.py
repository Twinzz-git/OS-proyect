import tkinter as tk
from process import Process
from CPU import CPU

cpu = CPU()
current_process = None 

def create_process():
    global current_process
    current_process = Process(pid=1, priority=3, size=50)
    status_label.config(text="Proceso creado (PID 1)")
    update_display()

def load_process():
    if current_process:
        cpu.load(current_process)
        status_label.config(text="Proceso cargado en CPU")
        update_display()

def clock_tick():
    cpu.execute()
    update_display()

def update_display():
    if cpu.getExecProcess():
        pc = cpu.getExecProcess().program_counter
        pc_label.config(text=f"Program Counter: {pc}")
    else:
        pc_label.config(text="Program Counter: N/A")

# Ventana principal
root = tk.Tk()
root.title("CPU Simulator")

# Botones
create_btn = tk.Button(root, text="Crear Proceso", command=create_process)
create_btn.pack(pady=5)

load_btn = tk.Button(root, text="Cargar en CPU", command=load_process)
load_btn.pack(pady=5)

tick_btn = tk.Button(root, text="Clock Tick", command=clock_tick)
tick_btn.pack(pady=5)

# Labels
status_label = tk.Label(root, text="Estado: Esperando")
status_label.pack(pady=5)

pc_label = tk.Label(root, text="Program Counter: 0")
pc_label.pack(pady=5)

root.mainloop()
