from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
import uuid, os

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

doctor_prompt = """
You are an emergency doctor.
Ask up to 5 questions.
Suggest possible causes, precautions, and advise medical help when needed.
"""

agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=doctor_prompt,
    checkpointer=InMemorySaver(),
)

config = {"configurable": {"thread_id": str(uuid.uuid4())}}

print("Doctor Agent Started")

while True:
    user_input = input("You: ")
    if user_input.lower() == "end":
        break

    result = agent.invoke(
        {"messages": [HumanMessage(content=user_input)]},
        config=config,
    )
    print(result["messages"][-1].content)
