import json
from typing import Type
from src.agent.state import EventRequired
from pydantic import BaseModel, ValidationError
from langchain.schema.output_parser import OutputParserException
from datetime import date, time, datetime


def get_partial_instructions(model: Type[BaseModel], fields: list[dict]) -> str:
        """
        Gera instruções JSON apenas para os campos escolhidos do modelo Pydantic.
        """
        schema = model.model_json_schema()
        list_of_fields = []
        for f in fields:
            for key in f.keys():
                list_of_fields.append(f[key])
        
        # pega só os campos desejados
        partial_schema = {
            "properties": {
                f: schema["properties"][f] for f in list_of_fields if f in schema["properties"]
            },
            "required": list_of_fields,  # força só esses campos
        }

        # monta instruções no mesmo estilo do PydanticOutputParser
        return (
            "The output should be formatted as a JSON instance that conforms to the JSON schema below.\n\n"
            f"Here is the output schema:\n```json\n{json.dumps(partial_schema, indent=2, ensure_ascii=False)}\n```"
        )


def format_event_for_human(event: dict) -> str:
    """Transforma um Event em uma mensagem amigável para humanos."""
    # Título
    title_str = event.get("title") if event.get("title") else "Não informado"

    # Data
    date_str = event.get("date_event").strftime("%d/%m/%Y") if event.get("date_event") else "Não informada"

    # Hora
    time_str = event.get("time_event").strftime("%H:%M") if event.get("time_event") else "Não informada"

    # Lembretes
    reminders = event.get("reminders")
    if reminders and len(reminders) > 0:
        reminders_str = "\n".join(
            [f"   - {r.get("reminderTime").strftime('%d/%m/%Y %H:%M')}" for r in reminders]
        )
    else:
        reminders_str = "Nenhum"

    # Montar mensagem
    message = f"""
Resumo do evento:
- *Título*: {title_str}
- *Data*: {date_str}
- *Horário*: {time_str}
- *Lembretes*:
{reminders_str}
Digite "ok" para confirmar ou inforque o que deseja modificar.
"""
    return message.strip()



def validate_event(event: dict):
    try:
        event_qualified = EventRequired(**event)
        data = event_qualified.model_dump()
        valid_fields = {key: value for key, value in data.items() if value is not None}
        return valid_fields, None

    except ValidationError as e:
        error_fields = [err["loc"][0] for err in e.errors()]

        valid_fields = {
            key: value for key, value in event.items()
            if key not in error_fields and value is not None
        }

        return valid_fields, str(e.errors())
    


if __name__ == "__main__":
    print(validate_event({"title": None, "date": None, "time": None}))