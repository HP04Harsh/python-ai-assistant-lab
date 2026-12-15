from state import create_state, add_action, record_observation, next_step, can_continue, finish

async def run_agent_loop(user_request, planner, execute_action, format_answer, tools, mcp_client):
    
    state = create_state(user_request)

    while can_continue(state):
        action_data = planner(state, tools) 
        tool_name = action_data.get("action")
        arguments = action_data.get("arguments", {})

        print(f"🤖 Planner selected: {tool_name} with {arguments}") 

        if tool_name == "FINISH":
            final_ans = format_answer(state)
            finish(state, final_ans)
            break 

     
        observation = await execute_action(action_data, state, mcp_client)

        add_action(state, f"{tool_name}({arguments})")
        record_observation(state, tool_name, observation)

        next_step(state)

    return state