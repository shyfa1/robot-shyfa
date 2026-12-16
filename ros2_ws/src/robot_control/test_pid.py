from pid_controller import PIDController

pid = PIDController(kp=1.0, ki=0.1, kd=0.05)

setpoint = 10.0
measurement = 7.0
dt = 0.1

output = pid.compute(setpoint, measurement, dt)

print("Setpoint:", setpoint)
print("Measurement:", measurement)
print("Error:", setpoint - measurement)
print("PID Output:", output)
