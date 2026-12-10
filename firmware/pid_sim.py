"""Simulasi respon step motor orde-1 dengan PID."""
from pid import PID


def simulate(kp=1.2, ki=0.4, kd=0.0, setpoint=100.0, steps=200, dt=0.05):
    pid, speed, hist = PID(kp, ki, kd), 0.0, []
    for _ in range(steps):
        u = pid.update(setpoint, speed, dt)
        speed += (u - speed) * dt  # model motor sederhana
        hist.append(speed)
    return hist


if __name__ == "__main__":
    h = simulate()
    print(f"kecepatan akhir: {h[-1]:.2f} (setpoint 100.0)")
