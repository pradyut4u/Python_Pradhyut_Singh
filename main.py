from langgraph.graph import StateGraph, END
from schema import AgentState
from nodes import Node
from decimal import Decimal

builder = StateGraph(AgentState)
builder.add_node("PercentageAgent", Node.percentage)
builder.add_node("ArithmeticAgent", Node.arithmetic)
builder.add_node("AuditAgent", Node.audit)

builder.set_entry_point("PercentageAgent")
builder.add_edge("PercentageAgent", "ArithmeticAgent")
builder.add_edge("ArithmeticAgent", "AuditAgent")

def year_manager(state: AgentState):
    if not state.get("audit_passed"): 
        return END
    
    if state["current_year"] > state["total_years"]:
        return END
    
    state["current_year"] += 1
    return "PercentageAgent"

builder.add_conditional_edges("AuditAgent", year_manager)
graph = builder.compile()

if __name__ == "__main__":
    value = input("Enter value: ")
    percentage = input("Enter percentage: ")
    total_years = input("Enter total years: ")
    initial_state = {
        "value": Decimal(value),
        "percentage": Decimal(percentage),
        "operand_b": Decimal('0'),
        "operation": "add",
        "current_year": 1,
        "total_years": int(total_years)
    }
    print("Initial Values:")
    print(f"  Principal: {initial_state['value']} | Rate: {initial_state['percentage']}% | Total Years: {initial_state['total_years']}")
    final_state = graph.invoke(initial_state, config={"recursion_limit": 500})
    print(f"Final Value: {final_state['value']}")