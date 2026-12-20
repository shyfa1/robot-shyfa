import unittest
from pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional(self):
        pid = PIDController(kp=2.0, ki=0.0, kd=0.0)
        output = pid.compute(10.0, 7.0, 1.0)
        self.assertAlmostEqual(output, 6.0)

    def test_integral(self):
        pid = PIDController(kp=0.0, ki=0.5, kd=0.0)
        output = pid.compute(10.0, 7.0, 2.0)
        self.assertAlmostEqual(output, 3.0)

    def test_derivative(self):
        pid = PIDController(kp=0.0, ki=0.0, kd=0.1)
        output = pid.compute(10.0, 7.0, 1.0)
        self.assertAlmostEqual(output, 0.3)

    def test_reset(self):
        pid = PIDController(kp=1.0, ki=1.0, kd=1.0)
        pid.compute(10.0, 7.0, 1.0)
        pid.reset()

        self.assertEqual(pid.integral, 0.0)
        self.assertEqual(pid.previous_error, 0.0)

    def test_invalid_dt(self):
        pid = PIDController(kp=1.0, ki=0.0, kd=0.0)

        with self.assertRaises(ValueError):
            pid.compute(10.0, 7.0, 0.0)

    def test_anti_windup(self):
        pid = PIDController(
            kp=0.0,
            ki=1.0,
            kd=0.0,
            integral_limit=2.0
        )

        for _ in range(5):
            pid.compute(10.0, 0.0, 1.0)

        self.assertEqual(pid.integral, 2.0)

    def test_anti_windup_negative(self):
        pid = PIDController(
            kp=0.0,
            ki=1.0,
            kd=0.0,
            integral_limit=2.0
        )

        for _ in range(5):
            pid.compute(0.0, 10.0, 1.0)

        self.assertAlmostEqual(pid.integral, -2.0)

    def test_anti_windup_recovery(self):
        pid = PIDController(
            kp=0.0,
            ki=1.0,
            kd=0.0,
            integral_limit=2.0
        )

        for _ in range(5):
            pid.compute(10.0, 0.0, 1.0)

        self.assertAlmostEqual(pid.integral, 2.0)

        pid.compute(0.0, 1.0, 1.0)
        self.assertAlmostEqual(pid.integral, 1.0)

        pid.compute(0.0, 1.0, 1.0)
        self.assertAlmostEqual(pid.integral, 0.0)

        pid.compute(0.0, 1.0, 1.0)
        self.assertAlmostEqual(pid.integral, -1.0)


if __name__ == "__main__":
    unittest.main()
