from sonic_py_common import device_info

CPLD = "/sys/bus/i2c/devices/6-0040/X204Y"


def detect_copper_ports():
    platform = (device_info.get_platform() or "").lower()
    if "24gt" in platform:
        return 24
    if "48gt" in platform:
        return 48
    raise RuntimeError(f"Unsupported CX204Y platform: {platform!r}")
