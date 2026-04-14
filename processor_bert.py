from sentence_transformers import SentenceTransformer
import joblib

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
classifier_model = joblib.load('model/log_classifier.joblib')

def classify_with_bert(log_message):
  message_embedded = embedding_model.encode(log_message)
  probabilities = classifier_model.predict_proba([message_embedded])[0]
  if max(probabilities) < 0.5:
    return 'Unknown'
  predicted_label = classifier_model.predict([message_embedded])[0]

  return predicted_label

if __name__ == '__main__':
  log_messages = [
    # HTTP Status
    'nova.osapi_compute.wsgi.server [req-4895c258-b2f8-488f-a2a3-4fae63982e48 113d3a99c3da401fbd62cc2caa5b96d2 54fadb412c4e40cdbaed9335e4c35a9e - - -] 10.11.10.1 "GET /v2/54fadb412c4e40cdbaed9335e4c35a9e/servers/detail HTTP/1.1" HTTP status code -  200 len: 211 time: 0.0968180',
    
    # Critical Error
    'Email service experiencing issues with sending',
    'Out of memory error detected in processing module',
    'Disk space critically low at 95% capacity',
    
    # Security Alert
    'Unauthorized login attempt from IP 203.45.67.89',
    'Brute force attack detected - 50 failed attempts in 5 minutes',
  ]

  for log in log_messages:
    label = classify_with_bert(log)
    print(log, '->', label)