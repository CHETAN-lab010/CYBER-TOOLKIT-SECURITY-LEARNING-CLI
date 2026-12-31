import platform
import os


def show_system_info():
    print("\n===== SYSTEM INFORMATION =====")

    print("Operating System :", platform.system())
    print("OS Version       :", platform.release())
    print("Machine          :", platform.machine())
    print("Processor        :", platform.processor())
    print("Python Version   :", platform.python_version())
    print("CPU Cores        :", os.cpu_count())
