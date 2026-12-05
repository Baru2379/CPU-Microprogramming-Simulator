
class ALU:

    def __init__(self):
        self.result = 0

    def execute(self, operation, a, b=0):

        carry = 0
        overflow = 0

        if operation == "ADD":
            raw = a + b
            self.result = raw & 0xFF

            carry = int(raw > 255)
            overflow = int(
                ((~(a ^ b) & (a ^ self.result)) & 0x80) != 0
            )

        elif operation == "SUB":
            self.result = (a - b) & 0xFF

            carry = int(a < b)
            overflow = int(
                (((a ^ b) & (a ^ self.result)) & 0x80) != 0
            )

        elif operation == "MUL":
            raw = a * b
            self.result = raw & 0xFF
            carry = int(raw > 255)

        elif operation == "AND":
            self.result = a & b

        elif operation == "OR":
            self.result = a | b

        elif operation == "XOR":
            self.result = a ^ b

        elif operation == "NOT":
            self.result = (~a) & 0xFF

        else:
            raise ValueError("Invalid ALU operation")

        # Update Zero and Sign flags
        zero = int(self.result == 0)
        sign = int((self.result & 0x80) != 0)

        return {
            "result": self.result,
            "ZF": zero,
            "CF": carry,
            "SF": sign,
            "OF": overflow
        }


# Test ALU independently
if __name__ == "__main__":

    alu = ALU()

    operations = [
        ("ADD", 30, 10),
        ("SUB", 30, 10),
        ("MUL", 5, 4),
        ("AND", 12, 10),
        ("OR", 12, 10),
        ("XOR", 12, 10),
        ("NOT", 12, 0)
    ]

    for op, a, b in operations:
        output = alu.execute(op, a, b)

        print(
            f"{op}: {a}, {b} "
            f"=> Result = {output['result']}, "
            f"Flags = {output}"
        )
