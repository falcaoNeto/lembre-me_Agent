from langgraph.graph import StateGraph, START, END
from src.agent.nodes import (
    query_events, 
    insert_events, 
    get_intention, 
    clarify_intention, 
    human_intervetion,
    extract_valeus_in_response,
    clarify_data_insert,
    adjust_data_insert,
    human_confirm,
    )
from src.agent.state import AgentState
from langgraph.checkpoint.memory import InMemorySaver




# Criar o grafo
graph = StateGraph(AgentState)

# Adicionar nós
graph.add_node("query_events", query_events)
graph.add_node("insert_events", insert_events)
graph.add_node("get_intention", get_intention)
graph.add_node("clarify_intention", clarify_intention)
graph.add_node("human_1", human_intervetion)
graph.add_node("human_2", human_intervetion) 
graph.add_node("human_confirm", human_confirm)
graph.add_node("extract_valeus_in_response", extract_valeus_in_response)
graph.add_node("clarify_data_insert", clarify_data_insert)
graph.add_node("adjust_data_insert", adjust_data_insert)
 


# # Configurar as arestas
# graph.add_edge(START, "get_intention")

def router_function(state: AgentState) -> str:
    return state.action

# graph.add_conditional_edges(
#     "get_intention",
#     router_function, 
#     {
#         "query": "query_events", 
#         "insert": "extract_valeus_in_response",
#         "unknown": "clarify_intention"
#     }
# )         

# graph.add_edge("clarify_intention", "human_1")
# graph.add_edge("human_1", "get_intention")

# testes diretos
graph.add_edge(START, "extract_valeus_in_response")

graph.add_conditional_edges(
    "extract_valeus_in_response",
    router_function, 
    {
        "ok": "human_confirm", 
        "incompleted": "clarify_data_insert",
    }
    
)

graph.add_edge("clarify_data_insert", "human_2")
graph.add_edge("human_2", "extract_valeus_in_response")


graph.add_conditional_edges(
    "human_confirm",
    router_function, 
    {
        "ok": "insert_events", 
        "wrong": "adjust_data_insert",
    }
)

graph.add_edge("adjust_data_insert", "human_confirm")
graph.add_edge("insert_events", END)
graph.add_edge("query_events", END)

memory = InMemorySaver()
app = graph.compile(checkpointer=memory)

