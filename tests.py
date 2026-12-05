
import unittest
from alu import ALU


class TestALU(unittest.TestCase):

    def setUp(self):
        self.alu = ALU()

    def test_add(self):
        self.assertEqual(self.alu.execute("ADD", 30, 10)["result"], 40)

    def test_sub(self):
        self.assertEqual(self.alu.execute("SUB", 30, 10)["result"], 20)

    def test_mul(self):
        self.assertEqual(self.alu.execute("MUL", 5, 4)["result"], 20)

    def test_and(self):
        self.assertEqual(self.alu.execute("AND", 12, 10)["result"], 8)

    def test_or(self):
        self.assertEqual(self.alu.execute("OR", 12, 10)["result"], 14)

    def test_xor(self):
        self.assertEqual(self.alu.execute("XOR", 12, 10)["result"], 6)

    def test_not(self):
        self.assertEqual(self.alu.execute("NOT", 12)["result"], 243)

    def test_zero_flag(self):
        self.assertEqual(self.alu.execute("SUB", 10, 10)["ZF"], 1)

    def test_carry_flag(self):
        self.assertEqual(self.alu.execute("ADD", 250, 10)["CF"], 1)

    def test_sign_flag(self):
        self.assertEqual(self.alu.execute("NOT", 0)["SF"], 1)

    def test_overflow_flag(self):
        self.assertEqual(self.alu.execute("ADD", 127, 1)["OF"], 1)


if __name__ == "__main__":
    unittest.main()
