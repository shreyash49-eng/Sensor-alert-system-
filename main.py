readings = [45, 30, 70, 35, 53, 24, 36, 58, 64, 70]

normal_count = 0
warning_count = 0
critical_count = 0

for temp in readings:
   status = classify(temp)
   print(f"{temp}°C -> {status})")
   
   if status == "Normal":
      normal_count = normal_count + 1
   elif status == "Warning":
      warning_count = warning_count + 1
   else:
      critical_count = critical_count + 1

print(f"\nSummary: {normal_count} Normal, {warning_count} Warning, {critical_count} Critical")
