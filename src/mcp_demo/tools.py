import platform
import socket

def get_system_info() -> str:
    """获取系统信息"""
    info : dict[str, str] = {
        "platform": platform.system(),
        "platform_release": platform.release(),
        "platform_version": platform.version(),
        "architecture": platform.machine(),
        "processor": platform.processor(),
        "hostname": socket.gethostname(),
    }
    return info

if __name__ == '__main__':
    print(get_system_info())