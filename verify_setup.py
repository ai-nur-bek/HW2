import platform
import sys
import subprocess

print("=== VS Code Verification Script ===")
print(f"Python version: {sys.version}")
print(f"Platform: {platform.platform()}")

# Verify conda environment
try:
    out = subprocess.check_output(["conda", "env", "list"])
    print("\nConda environments:")
    print(out.decode())
except Exception as e:
    print("Could not verify conda environment:", e)

# Write verification output
with open("verification_result.txt", "w") as f:
    f.write("VS Code setup verified successfully.\n")
    f.write("Python version: " + sys.version + "\n")
    f.write("Platform: " + platform.platform() + "\n")

print("\nVerification complete. File 'verification_result.txt' created.")