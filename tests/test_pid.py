import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "firmware"))
from pid import PID  # noqa: E402


class TestPID(unittest.TestCase):
    def test_proportional_only(self):
        pid = PID(kp=2.0, ki=0.0, kd=0.0)
        self.assertAlmostEqual(pid.update(10.0, 4.0, 0.1), 12.0)

    def test_zero_error_zero_output(self):
        pid = PID(kp=1.0, ki=0.0, kd=0.0)
        self.assertAlmostEqual(pid.update(5.0, 5.0, 0.1), 0.0)

    def test_integral_accumulates(self):
        pid = PID(kp=0.0, ki=1.0, kd=0.0)
        pid.update(1.0, 0.0, 0.5)
        self.assertAlmostEqual(pid.update(1.0, 0.0, 0.5), 1.0)


if __name__ == "__main__":
    unittest.main()
