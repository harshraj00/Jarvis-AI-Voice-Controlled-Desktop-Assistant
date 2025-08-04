'''
import openai

openai.api_key = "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"

response = openai.Completion.create(
    model = "text-davinci-003",
    prompt= "Write an email to boss for resignation",
    temperature = 0.7,
    max_tokens = 256,
    top_p=1,
    frequency_penalty=0,
    presence_penalty=0,

)

print(response)
'''



import openai

openai.api_key = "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"

print(openai.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user",
    "content": "Write an email to boss for resignation"}]).choices[0].message.content)
