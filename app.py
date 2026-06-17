from logger import log_event, get_logs

print(log_event("phone_detected"))
print(log_event("face_missing"))
print(log_event("multiple_persons"))

print("\nStored Logs:")
for log in get_logs():
    print(log)
