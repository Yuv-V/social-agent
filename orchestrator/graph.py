from langgraph.graph import StateGraph
from agents.content_agent import generate_content
from agents.media_agent import process_video
from agents.scheduling_agent import get_schedule_times
from agents.publishing_agent import schedule_post

class State(dict):
    pass

def content_node(state):
    state["content"] = generate_content(state["notes"])
    return state

def media_node(state):
    state["video"] = process_video(state["video_path"])
    return state

def scheduling_node(state):
    state["schedule"] = get_schedule_times()
    return state

def publishing_node(state):
    result = schedule_post(
        content=state["content"],
        media_path=state["video"],  # will need URL later
        scheduled_time=state["schedule"]["instagram"]
    )
    state["result"] = result
    return state

def build_graph():
    graph = StateGraph(State)

    graph.add_node("content", content_node)
    graph.add_node("media", media_node)
    graph.add_node("schedule", scheduling_node)
    graph.add_node("publish", publishing_node)

    graph.set_entry_point("content")

    graph.add_edge("content", "media")
    graph.add_edge("media", "schedule")
    graph.add_edge("schedule", "publish")

    return graph.compile()