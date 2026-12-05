
import tkinter as tk
from tkinter import ttk, messagebox

from cpu import CPU
from alu import ALU
from control_unit import ControlUnit
from microprogram import MicroProgram


# =====================================
# CREATE CPU COMPONENTS
# =====================================

cpu = CPU()
alu = ALU()
control_unit = ControlUnit(cpu, alu)
microprogram = MicroProgram("ADD")


# =====================================
# MAIN WINDOW
# =====================================

root = tk.Tk()
root.title("CPU Microprogramming Simulator")
root.geometry("1000x850")
root.minsize(850, 650)
root.configure(bg="#1e1e2e")


# =====================================
# HEADING
# =====================================

heading = tk.Label(
    root,
    text="CPU MICROPROGRAMMING SIMULATOR",
    font=("Arial", 20, "bold"),
    bg="#1e1e2e",
    fg="white"
)
heading.pack(pady=10)


# =====================================
# INPUT SECTION
# =====================================

input_frame = tk.LabelFrame(
    root,
    text="INSTRUCTION INPUT",
    font=("Arial", 12, "bold"),
    bg="#1e1e2e",
    fg="white",
    padx=10,
    pady=8
)
input_frame.pack(fill="x", padx=20, pady=5)

tk.Label(
    input_frame,
    text="ALU Operation:",
    bg="#1e1e2e",
    fg="white"
).grid(row=0, column=0, padx=8, pady=5)

operation_var = tk.StringVar(value="ADD")

operation_menu = ttk.Combobox(
    input_frame,
    textvariable=operation_var,
    values=["ADD", "SUB", "MUL", "AND", "OR", "XOR", "NOT"],
    state="readonly",
    width=12
)
operation_menu.grid(row=0, column=1, padx=8, pady=5)

tk.Label(
    input_frame,
    text="Operand A:",
    bg="#1e1e2e",
    fg="white"
).grid(row=0, column=2, padx=8, pady=5)

operand_a_entry = tk.Entry(input_frame, width=10)
operand_a_entry.insert(0, "30")
operand_a_entry.grid(row=0, column=3, padx=8, pady=5)

tk.Label(
    input_frame,
    text="Operand B:",
    bg="#1e1e2e",
    fg="white"
).grid(row=0, column=4, padx=8, pady=5)

operand_b_entry = tk.Entry(input_frame, width=10)
operand_b_entry.insert(0, "10")
operand_b_entry.grid(row=0, column=5, padx=8, pady=5)


# =====================================
# EXECUTION BUTTONS
# =====================================

button_frame = tk.Frame(
    root,
    bg="#1e1e2e"
)
button_frame.pack(fill="x", pady=8)

# These buttons are placed near the top
# so they remain visible.

load_button = tk.Button(
    button_frame,
    text="LOAD PROGRAM",
    command=lambda: load_program(),
    bg="#7c3aed",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15
)
load_button.pack(side="left", padx=8, expand=True)

step_button = tk.Button(
    button_frame,
    text="STEP",
    command=lambda: step_execution(),
    bg="#2563eb",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12
)
step_button.pack(side="left", padx=8, expand=True)

run_button = tk.Button(
    button_frame,
    text="RUN",
    command=lambda: run_execution(),
    bg="#16a34a",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12
)
run_button.pack(side="left", padx=8, expand=True)

reset_button = tk.Button(
    button_frame,
    text="RESET",
    command=lambda: reset_execution(),
    bg="#dc2626",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12
)
reset_button.pack(side="left", padx=8, expand=True)


# =====================================
# CPU REGISTERS
# =====================================

register_frame = tk.LabelFrame(
    root,
    text="CPU REGISTERS",
    font=("Arial", 12, "bold"),
    bg="#1e1e2e",
    fg="white",
    padx=10,
    pady=8
)
register_frame.pack(fill="x", padx=20, pady=5)

register_labels = {}

for i in range(8):

    name = f"R{i}"

    label = tk.Label(
        register_frame,
        text=f"{name} = 0",
        font=("Arial", 11),
        bg="#1e1e2e",
        fg="lightgreen",
        width=12
    )

    label.grid(
        row=i // 4,
        column=i % 4,
        padx=10,
        pady=5
    )

    register_labels[name] = label


# =====================================
# CPU COUNTERS
# =====================================

counter_frame = tk.LabelFrame(
    root,
    text="CPU COUNTERS",
    font=("Arial", 12, "bold"),
    bg="#1e1e2e",
    fg="white",
    padx=10,
    pady=5
)
counter_frame.pack(fill="x", padx=20, pady=5)

counter_label = tk.Label(
    counter_frame,
    text="PC: 0       MPC: 0",
    font=("Arial", 11),
    bg="#1e1e2e",
    fg="white"
)
counter_label.pack(pady=4)


# =====================================
# ALU INFORMATION
# =====================================

alu_frame = tk.LabelFrame(
    root,
    text="ALU INFORMATION",
    font=("Arial", 12, "bold"),
    bg="#1e1e2e",
    fg="white",
    padx=10,
    pady=5
)
alu_frame.pack(fill="x", padx=20, pady=5)

alu_label = tk.Label(
    alu_frame,
    text="Operation: Waiting",
    font=("Arial", 11),
    bg="#1e1e2e",
    fg="lightblue"
)
alu_label.pack(pady=3)

result_label = tk.Label(
    alu_frame,
    text="A: 0       B: 0       Result: 0",
    font=("Arial", 11),
    bg="#1e1e2e",
    fg="lightgreen"
)
result_label.pack(pady=3)


# =====================================
# CPU FLAGS
# =====================================

flags_frame = tk.LabelFrame(
    root,
    text="CPU FLAGS",
    font=("Arial", 12, "bold"),
    bg="#1e1e2e",
    fg="white",
    padx=10,
    pady=5
)
flags_frame.pack(fill="x", padx=20, pady=5)

flags_label = tk.Label(
    flags_frame,
    text="ZF = 0    CF = 0    SF = 0    OF = 0",
    font=("Arial", 11),
    bg="#1e1e2e",
    fg="lightgreen"
)
flags_label.pack(pady=3)


# =====================================
# MICROINSTRUCTION
# =====================================

instruction_frame = tk.LabelFrame(
    root,
    text="MICROINSTRUCTION",
    font=("Arial", 12, "bold"),
    bg="#1e1e2e",
    fg="white",
    padx=10,
    pady=5
)
instruction_frame.pack(fill="x", padx=20, pady=5)

instruction_label = tk.Label(
    instruction_frame,
    text="Ready to execute",
    font=("Arial", 10),
    bg="#1e1e2e",
    fg="white"
)
instruction_label.pack(pady=3)


# =====================================
# EXECUTION HISTORY
# =====================================

history_frame = tk.LabelFrame(
    root,
    text="EXECUTION HISTORY",
    font=("Arial", 12, "bold"),
    bg="#1e1e2e",
    fg="white",
    padx=8,
    pady=5
)
history_frame.pack(fill="both", expand=True, padx=20, pady=5)

history_text = tk.Text(
    history_frame,
    height=5,
    bg="#11111b",
    fg="white",
    font=("Consolas", 9)
)
history_text.pack(fill="both", expand=True)


# =====================================
# UPDATE DISPLAY
# =====================================

def update_display():

    for name in cpu.registers:

        value = cpu.read_register(name)

        register_labels[name].config(
            text=f"{name} = {value}"
        )

    counter_label.config(
        text=f"PC: {cpu.PC}       MPC: {cpu.MPC}"
    )

    flags_label.config(
        text="    ".join(
            f"{name} = {value}"
            for name, value in cpu.flags.items()
        )
    )

    result_label.config(
        text=f"A: {control_unit.A}       "
             f"B: {control_unit.B}       "
             f"Result: {control_unit.alu_result}"
    )


# =====================================
# LOAD PROGRAM
# =====================================

def load_program():

    global microprogram

    try:

        a = int(operand_a_entry.get())
        b = int(operand_b_entry.get())

        if not (0 <= a <= 255 and 0 <= b <= 255):
            raise ValueError

        selected_operation = operation_var.get()

        cpu.reset()

        cpu.write_register("R1", a)
        cpu.write_register("R2", b)

        control_unit.A = 0
        control_unit.B = 0
        control_unit.alu_result = 0
        control_unit.history.clear()

        microprogram = MicroProgram(selected_operation)

        history_text.delete("1.0", tk.END)

        instruction_label.config(
            text=f"Loaded: {selected_operation}"
        )

        alu_label.config(
            text=f"Operation: {selected_operation}"
        )

        update_display()

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Enter valid integers between 0 and 255."
        )


# =====================================
# STEP EXECUTION
# =====================================

def step_execution():

    instruction = microprogram.get_instruction(cpu.MPC)

    if instruction is None:

        instruction_label.config(
            text="Program completed!"
        )
        return

    output = control_unit.execute_microinstruction(
        instruction
    )

    operation = instruction["operation"]

    instruction_label.config(
        text=f"MPC {output['MPC']}: {instruction}"
    )

    if operation == "ALU":

        alu_label.config(
            text=f"Operation: {instruction['alu_operation']}"
        )

    history_text.insert(
        tk.END,
        f"MPC {output['MPC']}: {operation} | "
        f"A={output['A']} | B={output['B']} | "
        f"Result={output['ALU Result']}\n"
    )

    history_text.see(tk.END)

    update_display()


# =====================================
# RUN EXECUTION
# =====================================

def run_execution():

    while microprogram.get_instruction(cpu.MPC) is not None:

        step_execution()

    instruction_label.config(
        text="Program execution completed!"
    )


# =====================================
# RESET EXECUTION
# =====================================

def reset_execution():

    cpu.reset()

    control_unit.A = 0
    control_unit.B = 0
    control_unit.alu_result = 0
    control_unit.history.clear()

    history_text.delete("1.0", tk.END)

    instruction_label.config(
        text="Ready to execute"
    )

    alu_label.config(
        text="Operation: Waiting"
    )

    update_display()


# =====================================
# START APPLICATION
# =====================================

update_display()

root.mainloop()


