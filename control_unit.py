
class ControlUnit:

    def __init__(self, cpu, alu):
        self.cpu = cpu
        self.alu = alu

        # Temporary CPU registers used by the ALU
        self.A = 0
        self.B = 0
        self.alu_result = 0

        # Execution history
        self.history = []

    def execute_microinstruction(self, microinstruction):

        operation = microinstruction["operation"]

        # Step 1: Load first operand
        if operation == "LOAD_A":
            register = microinstruction["source"]
            self.A = self.cpu.read_register(register)

        # Step 2: Load second operand
        elif operation == "LOAD_B":
            register = microinstruction["source"]
            self.B = self.cpu.read_register(register)

        # Step 3: Execute ALU operation
        elif operation == "ALU":
            alu_operation = microinstruction["alu_operation"]

            output = self.alu.execute(
                alu_operation,
                self.A,
                self.B
            )

            self.alu_result = output["result"]

            # Update CPU flags
            for flag in ["ZF", "CF", "SF", "OF"]:
                self.cpu.flags[flag] = output[flag]

            destination = microinstruction["destination"]

            self.cpu.write_register(
                destination,
                self.alu_result
            )

        # Step 4: Finish instruction
        elif operation == "END":
            self.cpu.PC += 1

        else:
            raise ValueError(
                "Unknown microinstruction: " + operation
            )

        # Record execution
        self.history.append({
            "MPC": self.cpu.MPC,
            "operation": operation,
            "A": self.A,
            "B": self.B,
            "ALU Result": self.alu_result
        })

        # Move to next microinstruction
        self.cpu.MPC += 1

        return self.history[-1]
