
import unittest

from cpu import CPU
from alu import ALU
from control_unit import ControlUnit
from microprogram import MicroProgram


class TestCPUIntegration(unittest.TestCase):

    def test_complete_add_execution(self):
        cpu = CPU()
        alu = ALU()
        control = ControlUnit(cpu, alu)
        program = MicroProgram("ADD")

        cpu.write_register("R1", 30)
        cpu.write_register("R2", 10)

        while True:
            instruction = program.get_instruction(cpu.MPC)

            if instruction is None:
                break

            control.execute_microinstruction(instruction)

        self.assertEqual(cpu.read_register("R3"), 40)
        self.assertEqual(cpu.PC, 1)
        self.assertEqual(cpu.MPC, 4)

    def test_complete_sub_execution(self):
        cpu = CPU()
        alu = ALU()
        control = ControlUnit(cpu, alu)
        program = MicroProgram("SUB")

        cpu.write_register("R1", 30)
        cpu.write_register("R2", 10)

        while True:
            instruction = program.get_instruction(cpu.MPC)

            if instruction is None:
                break

            control.execute_microinstruction(instruction)

        self.assertEqual(cpu.read_register("R3"), 20)


if __name__ == "__main__":
    unittest.main()
