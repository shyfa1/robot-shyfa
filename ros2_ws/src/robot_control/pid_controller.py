class PIDController:
    def __init__(self, kp, ki, kd, integral_limit=10.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.integral_limit = integral_limit
        self.previous_error = 0.0
        self.integral = 0.0

    def compute(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")

        error = setpoint - measurement

        self.integral += error * dt

        # Anti-windup menggunakan integral clamping
        self.integral = max(
            -self.integral_limit,
            min(self.integral, self.integral_limit)
        )

        derivative = (error - self.previous_error) / dt

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error

        return output

    def reset(self):
        self.previous_error = 0.0
        self.integral = 0.0
