from groq import Groq
from dotenv import load_dotenv

load_dotenv()

groq = Groq()

def classify_with_llm(log_message):
  prompt = f'''Classify these logs into one of the following categories:
  (1) Workflow Error, (2) Deprecation Warning.
  If you can't figure out the category, just return "Unclassified" or "Unknown"
  Just return the log category name. Don't even return the number (1) or (2), just the simple category name. No preamble.
  Log Message: {log_message}.
  '''
  chat_completion = groq.chat.completions.create(
      model="llama-3.3-70b-versatile",
      messages=[
        {
          "role": "user",
          "content": prompt
        }
      ],
  )

  return chat_completion.choices[0].message.content


if __name__ == "__main__":
  print(classify_with_llm('Support for legacy authentication methods will be discontinued after 2025-06-01.'))
  print(classify_with_llm('Customer follow-up process for lead ID 5621 failed due to missing next action'))
