import platform
import shutil
import subprocess

print("===== NANO AI SYSTEM CHECK =====")
print("System:", platform.system())
print("Python:", platform.python_version())

for tool in ["node", "npm", "git"]:
    path = shutil.which(tool)

    if path:
        result = subprocess.run(
            [tool, "--version"],
            capture_output=True,
            text=True
        )
        print(tool.upper() + ":", result.stdout.strip())
    else:
        print(tool.upper() + ": Not found")

print("===============================")
print("NANO AI System Check Complete!")
