from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_template = ChatPromptTemplate([
    ("system", "You are a helpful support agent."),
    MessagesPlaceholder(variable_name="history"),  # earlier messages go here
    ("human", "{query}"),
])

# In a real app this comes from a database
chat_history = [
    HumanMessage("I want a refund for order 1234."),
    AIMessage("Your refund was requested. It takes 5 to 7 working days."),
]

prompt = chat_template.invoke({"history": chat_history, "query": "Where is my refund?"})

for message in prompt.messages:
    print(f"{message.type}: {message.content}")
