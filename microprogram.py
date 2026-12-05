

class MicroProgram:

    def __init__(self, alu_operation="ADD"):

        # Supported ALU operations
        valid_operations = [
            "ADD", "SUB", "MUL",
            "AND", "OR", "XOR", "NOT"
        ]

        alu_operation = alu_operation.upper()

        if alu_operation not in valid_operations:
            raise ValueError("Invalid ALU operation")

        # Generate microinstructions
        self.instructions = [
            {
                "operation": "LOAD_A",
                "source": "R1"
            },
            {
                "operation": "LOAD_B",
                "source": "R2"
            },
            {
                "operation": "ALU",
                "alu_operation": alu_operation,
                "destination": "R3"
            },
            {
                "operation": "END"
            }
        ]

    def get_instruction(self, mpc):

        if 0 <= mpc < len(self.instructions):
            return self.instructions[mpc]

        return None

    def display(self):

        print("\n========== MICROPROGRAM ==========")

        for address, instruction in enumerate(self.instructions):
            print(f"MPC {address}: {instruction}")

        print("==================================")
