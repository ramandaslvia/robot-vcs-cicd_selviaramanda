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

    def test_output_saturates(self):
        pid = PID(kp=10.0, ki=0.0, kd=0.0, out_min=-50.0, out_max=50.0)
        self.assertEqual(pid.update(100.0, 0.0, 0.1), 50.0)

    def test_antiwindup_limits_integral(self):
        pid = PID(kp=1.0, ki=1.0, kd=0.0, out_min=-10.0, out_max=10.0)
        for _ in range(1000):
            pid.update(100.0, 0.0, 0.1)
        self.assertLess(pid.integral, 20.0)


if __name__ == "__main__":
    unittest.main()
