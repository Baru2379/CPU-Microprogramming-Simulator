class CPU:
    def __init__(self):
        # 8 general-purpose 8-bit registers
        self.registers = {
            f"R{i}": 0 for i in range(8)
        }

        # CPU counters and instruction register
        self.PC = 0
        self.MPC = 0
        self.IR = None

        # CPU status flags
        self.flags = {
            "ZF": 0,  # Zero Flag
            "CF": 0,  # Carry Flag
            "SF": 0,  # Sign Flag
            "OF": 0   # Overflow Flag
        }

    def write_register(self, name, value):
        name = name.upper()

        if name not in self.registers:
            raise ValueError("Invalid register: " + name)

        # Store only 8 bits
        self.registers[name] = value & 0xFF

    def read_register(self, name):
        name = name.upper()

        if name not in self.registers:
            raise ValueError("Invalid register: " + name)

        return self.registers[name]

    def reset(self):
        for register in self.registers:
            self.registers[register] = 0

        self.PC = 0
        self.MPC = 0
        self.IR = None

        for flag in self.flags:
            self.flags[flag] = 0

    def display(self):
        print("\n========== CPU STATUS ==========")

        print("\nRegisters:")
        for name, value in self.registers.items():
            print(f"{name} = {value:3d} ({value:08b})")

        print("\nProgram Counter (PC):", self.PC)
        print("Microprogram Counter (MPC):", self.MPC)
        print("Instruction Register (IR):", self.IR)

        print("\nFlags:")
        for name, value in self.flags.items():
            print(f"{name} = {value}")

        print("================================")


# Test the CPU
if __name__ == "__main__":
    cpu = CPU()

    cpu.write_register("R1", 30)
    cpu.write_register("R2", 10)

    cpu.display()
