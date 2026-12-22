import platform
from datetime import datetime

class NanoTools:
    def system_info(self):
        return {
            "system": platform.system(),
            "platform": platform.platform(),
            "python": platform.python_version()
        }

    def current_time(self):
        return datetime.now().astimezone().isoformat()

    def status(self):
        return {
            "name": "NANO AI Tools Engine",
            "status": "online",
            "tools": ["system_info", "current_time"]
        }

nano_tools = NanoTools()

if __name__ == "__main__":
    print(nano_tools.status())
