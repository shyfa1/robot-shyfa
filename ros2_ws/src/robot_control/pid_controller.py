class PIDController:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.previous_error = 0.0
        self.integral = 0.0

    def compute(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")

        error = setpoint - measurement

        self.integral += error * dt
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
