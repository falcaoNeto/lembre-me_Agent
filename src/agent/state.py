from pydantic import BaseModel, Field
from typing import Any, List, Type, Optional
from langgraph.graph.message import add_messages
from typing_extensions import Annotated
from datetime import date, time, datetime




class ReminderRequired(BaseModel):
    reminderTime: datetime = Field(None, description="data e horario do lembrete no formato YYYY-MM-DD HH:MM")
class EventRequired(BaseModel):
    title: str = Field(None, description="Nome do evento")
    date_event: date = Field(None, description="data do evento no formato YYYY-MM-DD")
    time_event: time = Field(None, description="horario do evento no formato HH:MM")
    reminders: Annotated[List[ReminderRequired], Field(min_length=1)] = Field(None, description="Lista de lembretes no formato data e horario do lembrete no formato YYYY-MM-DD HH:MM")


class Reminder(BaseModel):
    reminderTime: Optional[datetime] = Field(None, description="data e horario do lembrete no formato YYYY-MM-DD HH:MM")
class Event(BaseModel):
    title: Optional[str] = Field(None, description="Nome do evento")
    date_event: Optional[date] = Field(None, description="data do evento no formato YYYY-MM-DD")
    time_event: Optional[time] = Field(None, description="horario do evento no formato HH:MM")
    reminders: Optional[Annotated[List[Reminder], Field(min_length=1)]] = Field(None, description="Lista de lembretes no formato data e horario do lembrete no formato YYYY-MM-DD HH:MM")

class AgentState(BaseModel):
    messages: Annotated[list, add_messages] = None
    message_clarify: str = None
    action: str = None
    username: str = None
    is_pending: bool = False
    event_to_insert: Event = Event()
    errors_to_adjust: str = None
    adjust_data_message: bool = None
    insert: bool = False



if __name__ == "__main__":
#     state = AgentState()
#     dado = state.event_to_insert
#     empty_fields = []
#     for field_name, field_info in dado.__class__.model_fields.items():
#         value = getattr(dado, field_name)
#         if value is None:
#             empty_fields.append({
#                 "field": field_name,
#                 "description": field_info.description
#             })


#     print(empty_fields)

#     string = """The output should be formatted as a JSON instance that conforms to the JSON schema below.

# As an example, for the schema {"properties": {"foo": {"title": "Foo", "description": "a list of strings", "type": "array", "items": {"type": "string"}}}, "required": ["foo"]}
# the object {"foo": ["bar", "baz"]} is a well-formatted instance of the schema. The object {"properties": {"foo": ["bar", "baz"]}} is not well-formatted.

# Here is the output schema:
# ```
# {"$defs": {"Reminder": {"properties": {"reminderTime": {"default": null, "description": "data e horario do lembrete no formato YYYY-MM-DD HH:MM", "format": "date-time", 
# "title": "Remind Datatime", "type": "string"}}, "title": "Reminder", "type": "object"}}, "properties": {"title": {"default": null, "description": "Nome do evento", "title": 
# "Title", "type": "string"}, "date_event": {"default": null, "description": "data do evento no formato YYYY-MM-DD", "format": "date", "title": "Date Event", "type": "string"}, 
# "time_event": {"default": null, "description": "horario do evento no formato HH:MM", "format": "time", "title": "Time Event", "type": "string"}, "reminders": {"default": null, 
# "description": "Lista de lembretes no formato data e horario do lembrete no formato YYYY-MM-DD HH:MM", "items": {"$ref": "#/$defs/Reminder"}, "minItems": 1, "title": 
# "Reminders", "type": "array"}}}"""

#     import json

#     def get_partial_instructions(model: Type[BaseModel], fields: list[dict]) -> str:
#         """
#         Gera instruções JSON apenas para os campos escolhidos do modelo Pydantic.
#         """
#         schema = model.model_json_schema()
#         list_of_fields = []
#         for f in fields:
#             for key in f.keys():
#                 list_of_fields.append(f[key])
        
#         # pega só os campos desejados
#         partial_schema = {
#             "properties": {
#                 f: schema["properties"][f] for f in list_of_fields if f in schema["properties"]
#             },
#             "required": list_of_fields,  # força só esses campos
#         }

#         # monta instruções no mesmo estilo do PydanticOutputParser
#         return (
#             "The output should be formatted as a JSON instance that conforms to the JSON schema below.\n\n"
#             f"Here is the output schema:\n```json\n{json.dumps(partial_schema, indent=2, ensure_ascii=False)}\n```"
#         )
    
#     print(get_partial_instructions(Event, empty_fields))


    dado1 = Event(**{
        "title": "Teste",
        "date_event": "2023-10-10"
    })

    print(dado1)

    dict2 = {
        "time_event": "10:10",
    }

    dado2 = dado1.model_copy(update=dict2)

    print(dado2)