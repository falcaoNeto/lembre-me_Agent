import yaml
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from rich import print

class PromptManager:
    def __init__(self, yaml_path = "src/agent/prompts.yaml"):
        with open(yaml_path) as f:
            self.prompts = yaml.safe_load(f)

    def build_prompt(self, key: str):
        if key not in self.prompts:
            raise ValueError(f"Nó '{key}' não encontrado no YAML")
        
        node = self.prompts[key]
        system_msg = SystemMessagePromptTemplate.from_template(node["system"])
        system_msg_output = SystemMessagePromptTemplate.from_template(node["output_format"])
        human_msg = HumanMessagePromptTemplate.from_template(node["user"])
        chat_prompt = ChatPromptTemplate.from_messages([system_msg, human_msg, system_msg_output])
        return chat_prompt



if __name__ == "__main__":
    prompt_manager = PromptManager()
    r = prompt_manager.build_prompt("analisa_intencao")
    print(r, type(r)) 