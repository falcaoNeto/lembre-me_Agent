from src.agent.graph import app
from langgraph.types import Command
from rich import print



class AgentService:
    def __init__(self):
        self._graph = app


    def post_message(self, data: dict):
        message = data.get("message")
        id = data.get("id")
        name = data.get("name")

        config = {"configurable": {"thread_id": id}}
    
        checkpoint_saver = self._graph.get_state(config)
        initial_state = {"messages": [{"role": "user", "content": message}], "username": name}
    
        if checkpoint_saver.values.get("is_pending") == True:
            dado = self._graph.invoke(Command(resume=message), config)
            print(dado)
            if dado.get("insert") == True:
                 self._graph.checkpointer.delete_thread(thread_id=id)

                 print(checkpoint_saver.values)

            return dado
        
        dado = self._graph.invoke(initial_state, config)
        return dado
    
