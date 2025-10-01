from src.agent.state import AgentState
from src.clients.openAI import OpenAI
from src.agent.promptManeger import PromptManager
from src.agent.parsers import (
    router_output_parser, 
    str_output_parser,
    extract_values_in_response_output_parser,
    json_output_parser

    
    )
from src.agent.state import EventRequired
from langgraph.types import interrupt
from rich import print
import logging
from pydantic import ValidationError
from langchain.schema.output_parser import OutputParserException
import json
from src.agent.helpers import get_partial_instructions, format_event_for_human, validate_event
from datetime import datetime, timedelta, timezone

logging.basicConfig(
    level=logging.INFO,  # ou DEBUG
    format="%(asctime)s [%(levelname)s] %(message)s"
)


def insert_events(state: AgentState):
   logging.info("estou pelo insert_events")
   message = "Inserido com sucesso!"
   print(message)
   return {"messages": [{"role": "user", "content": message}], "insert": True}


def query_events(state: AgentState) -> AgentState:
    logging.info("estou pelo query_events")
    return {"messages": [{"role": "user", "content": "estou pelo query_events"}]}


def get_intention(state: AgentState) -> AgentState:
    logging.info("passei pelo get_intention")
    try:
        message = state.messages[-1].content
        username = state.username
        if not message:
            raise ValueError("No message found in the state.")
        
        prompt = PromptManager().build_prompt("analisa_intencao")
        
        openai = OpenAI()
        llm = openai.get_client()
        chain = prompt | llm | router_output_parser

        response = chain.invoke({
            "query": message,
            "username": username,
            "output_parser": router_output_parser.get_format_instructions()
        })
        return {"action": response.action}
    
    except ValueError as e:
        raise ValueError(f"Error: {str(e)}")
    except Exception as e:
        raise Exception(f"Error unexpected: {str(e)}")
    

def clarify_intention(state: AgentState):
    logging.info("passei pelo clarify_intention")
    try:
        message = state.messages[-1]
        username = state.username
        openai = OpenAI()
        llm = openai.get_client()
        prompt = PromptManager().build_prompt("clarify_intention")
        chain = prompt | llm | str_output_parser
        response = chain.invoke({
            "query": message,
            "username": username,
            "output_parser": ""
        })
        
        return {"messages": [{"role": "assistant", "content": response}], "is_pending": True}
    except ValueError as e:
        raise ValueError(f"Error: {str(e)}")
    


def human_intervetion(state: AgentState):
    logging.info("estou pelo human_intervetion")
    try:
        message = state.messages[-1]
        response = interrupt({"message_clarify": message.content})

        return {"messages": [{"role": "user", "content": response}], "is_pending": False}
    except ValueError as e:
        raise ValueError(f"Error: {str(e)}")
    

    
def extract_valeus_in_response(state: AgentState) -> AgentState:
    logging.info("estou pelo extract_valeus_in_response")
    try:
        message = state.messages[-1].content
        username = state.username
        event = state.event_to_insert
        empty_fields = []
        conrrected_fields = []
        for field_name, field_info in event.__class__.model_fields.items():
            value = getattr(event, field_name)
            if value is None:
                empty_fields.append({
                    "field": field_name,
                    "description": field_info.description
                })

        for key, value in event.model_dump().items():
            if value is not None:
                conrrected_fields.append({
                    key: value
                })
            

        openai = OpenAI()
        llm = openai.get_client()
        prompt = PromptManager().build_prompt("extract_values_in_response")
        chain = prompt | llm | json_output_parser

        
        final_prompt = prompt.format(
            query=message,
            event=conrrected_fields,
            empty_fields=empty_fields,
            username=username,
            output_parser=get_partial_instructions(EventRequired, empty_fields),
            date_today=datetime.now(tz=timezone(timedelta(hours=-3))).strftime("%Y-%m-%d %H:%M")
        )
        print(final_prompt)
        response = chain.invoke({
        "query": message,
        "event": conrrected_fields,
        "empty_fields": empty_fields,
        "username": username,
        "output_parser": get_partial_instructions(EventRequired, empty_fields),
        "date_today": datetime.now(tz=timezone(timedelta(hours=-3))).date()
        })
            
        
        print("-------Dictionary response apenas com os campos extraidos da resposta-----------")
        print(response)
        print("--------------------------------------------------------------------------------")
        parcial_event = state.event_to_insert.model_copy(update=response)
        print("-------Evento parcial com os campos extraidos da resposta + campos atuais-----------")
        print(parcial_event)
        print("--------------------------------------------------------------------------------")

        dict_verify = parcial_event.model_dump() 
        valid_fields, errors = validate_event(dict_verify)

        if errors is None:
            event = state.event_to_insert.model_copy(update=valid_fields)
            return {"event_to_insert": event.model_dump(), "action": "ok", "is_pending": True}

        if errors is not None:
            event = state.event_to_insert.model_copy(update=valid_fields)    
            return {"event_to_insert": event.model_dump(), "errors_to_adjust": errors, "action": "incompleted"}

        if not valid_fields and  not errors:
            raise ValueError("No valid fields found in the response.")
        
    
    except ValueError as e:
        raise ValueError(f"Error: {str(e)}")
    except Exception as e:
        raise Exception(f"Error unexpected: {str(e)}")
    

def clarify_data_insert(state: AgentState):
    logging.info("passei pelo clarify_data_insert")
    try:
        event = state.event_to_insert
        empty_fields = []
        for field_name, field_info in event.__class__.model_fields.items():
            value = getattr(event, field_name)
            if value is None:
                empty_fields.append({
                    "field": field_name,
                    "description": field_info.description
                })
        username = state.username
        openai = OpenAI()
        llm = openai.get_client()
        prompt = PromptManager().build_prompt("clarify_data_insert")
        chain = prompt | llm | str_output_parser
        response = chain.invoke({
            "empty_fields": empty_fields,
            "username": username,
            "errors": state.errors_to_adjust,
            "output_parser": ""
        })
        
        return {"messages": [{"role": "assistant", "content": response}], "is_pending": True}
    except ValueError as e:
        raise ValueError(f"Error: {str(e)}")
    except Exception as e:
        raise Exception(f"Error unexpected: {str(e)}")





def human_confirm(state: AgentState):
    logging.info("estou pelo human_confirm")
    try:
        event = state.event_to_insert.model_dump()
        print(event)
        event_string = format_event_for_human(event)

        if state.adjust_data_message:
            message = state.messages[-1].content
            response = interrupt({"message_clarify": message})
            if response == "ok":
                return {"action": "ok", "messages": [{"role": "user", "content": response}], "is_pending": False}

            return {"action": "wrong", "messages": [{"role": "user", "content": response}], "is_pending": False}


        response = interrupt({"message_clarify": event_string})

        print(response)
        print(type(response))

        if response == "ok":
            return {"action": "ok", "messages": [{"role": "user", "content": response}], "is_pending": False}

        return {"action": "wrong", "messages": [{"role": "user", "content": response}], "is_pending": False}
    
    except ValueError as e:
        raise ValueError(f"Error: {str(e)}")


def adjust_data_insert(state: AgentState):
    logging.info("estou pelo adjust_data_insert")
    message = state.messages[-1].content
    event = state.event_to_insert
    try:
        openai = OpenAI()
        llm = openai.get_client()
        prompt = PromptManager().build_prompt("adjust_data_insert")
        chain = prompt | llm | extract_values_in_response_output_parser
        response = chain.invoke({
            "query": message,
            "event": event,
            "username": state.username,
            "output_parser": extract_values_in_response_output_parser.get_format_instructions()
        })
        return {"event_to_insert": response, "is_pending": True}
    except OutputParserException as e:
        message = "Poderia me informar mais claramente as informacoes que deseja alterar?"
        return {"messages": [{"role": "user", "content": message}], "is_pending": True, "adjust_data_message": True}
    except ValueError as e:
        raise ValueError(f"Error: {str(e)}")
    except Exception as e:
        raise Exception(f"Error unexpected: {str(e)}")
    




