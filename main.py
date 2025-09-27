
import requests
from bs4 import BeautifulSoup


def extract_text_from_url(url):
    response = requests.get(url)
    if response.status_code == 200:
      soup = BeautifulSoup(response.text, 'html.parser')
      for script in soup(["script", "style"]):
        script.decompose()
      text = soup.get_text(separator=' ')
      #limpar texto
      lines = (line.strip() for line in text.splitlines())
      chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
      text = '\n'.join(chunk for chunk in chunks if chunk)
      return text
    else:
      print(f"Failed to retrieve the webpage. Status code: {response.status_code}")
      return None

from openai import AzureOpenAI

endpoint = "Your Azure OpenAI endpoint"
model_name = "gpt-4"
deployment = "gpt-4"

subscription_key = "Your Azure subscription key"
api_version = "2024-12-01-preview"

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=subscription_key,
)
def translate_article(text, lang):
  messages = [
      ("system" , "Você atua como tradutor de textos"),
      ("user", )
  ]
  response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "Você atua como tradutor de textos",
        },
        {
            "role": "user",
            "content": f"traduza o {text} para o idioma {lang} e responda em markdown",
        }
    ],
    max_tokens=4096,
    temperature=1.0,
    top_p=1.0,
    model=deployment
)

  print(response.choices[0].message.content)
  return response.choices[0].message.content

url = 'https://dev.to/swathi_macha/git-from-zero-to-first-commit-developer-journey-begins-170d'
text_from_url = extract_text_from_url(url)
response = translate_article(text_from_url, "portugues")
print(response)
