import access_control
import media_engine

print("=== ACCESS CONTROL SYSTEM ===")
result = access_control.authorize()
print("Final Decision:", result)

print("\n=== SIGNAL SHUTDOWN SIMULATION ===")

power = 7 + len("DRAKE")
total = access_control.signal_shutdown(power)

print("Total Recursive Calls:", total)

print("\n=== MEDIA STREAM ENGINE ===")
media_engine.run_stream()