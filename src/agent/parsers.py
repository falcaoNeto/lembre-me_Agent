from typing import Literal, List
from pydantic import BaseModel, Field, conlist
from langchain.output_parsers import PydanticOutputParser
from langchain_core.output_parsers.json import JsonOutputParser 
from langchain_core.output_parsers.string import StrOutputParser
from src.agent.state import Event

class RouterOutput(BaseModel):
    action: Literal["query", "insert", "unknown"] 

router_output_parser = PydanticOutputParser(pydantic_object=RouterOutput)

str_output_parser = StrOutputParser()

json_output_parser = JsonOutputParser()

extract_values_in_response_output_parser = PydanticOutputParser(pydantic_object=Event)


