"""Pengendali PID sederhana untuk kecepatan motor (dengan anti-windup)."""


class PID:
    def __init__(self, kp, ki, kd, out_min=-100.0, out_max=100.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt harus > 0")
        error = setpoint - measurement
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        u = self.kp * error + self.ki * (self.integral + error * dt) + self.kd * derivative
        # anti-windup (conditional integration): integral hanya bertambah
        # bila keluaran belum jenuh atau error mengurangi kejenuhan
        if (self.out_min < u < self.out_max) or (u >= self.out_max and error < 0) or (u <= self.out_min and error > 0):
            self.integral += error * dt
        u = self.kp * error + self.ki * self.integral + self.kd * derivative
        return max(self.out_min, min(self.out_max, u))
