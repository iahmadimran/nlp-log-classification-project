import re 

def classify_with_regex(log_message):
  regex_patterns = {
    r"User User\d+ logged (in|out).": "User Action",
    r"Backup (started|ended) at .*": "System Notification",
    r"Backup completed successfully.": "System Notification",
    r"System updated to version .*": "System Notification",
    r"File .* uploaded successfully by user .*": "System Notification",
    r"Disk cleanup completed successfully.": "System Notification",
    r"System reboot initiated by user .*": "System Notification",
    r"Account with ID .* created by .*": "User Action",
    r"(nova|alpha\.\w+).*(\[req-[a-zA-Z0-9-]+\])?.*(HTTP)": "HTTP Status",
    r"(nova|alpha\.\w+).*(\[req-[a-zA-Z0-9-]+\])?.*(Resource|final resource view|total vcpu|vcpus)": "Resource Usage"
  }

  for pattern, label in regex_patterns.items():
    if re.search(pattern, log_message, re.IGNORECASE):
      return label
  return None


if __name__ == "__main__":
  print(classify_with_regex('User User534 logged out.'))
  print(classify_with_regex('Backup started at kajdsljfl'))
  print(classify_with_regex('File file2.txt uploaded successfully by user 894.'))
  print(classify_with_regex('Account with ID 7837 created by user 9493'))
  print(classify_with_regex('Hey Bro, enjoy brother.'))