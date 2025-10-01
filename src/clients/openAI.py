from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

class OpenAI:
    def __init__(self):
        self._client = ChatOpenAI(temperature=0.1, model="gpt-5-nano-2025-08-07")

    def get_client(self):
        return self._client
    
    















if __name__ == '__main__':
    openai = OpenAI()
    client = openai.get_client()
    print(client)