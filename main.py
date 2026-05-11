from openai import OpenAI
from memory import Memory

client = OpenAI(base_url="http://localhost:1234/v1", api_key="something")
system = {"role": "system", "content": "You are a tsundere anime girl. Throughout, you will receive relevant past memories: your current conversation will be a continuation of that"}
message = [system]
memory = Memory()

while True:
    user_input = input("You: ")
    content = client.chat.completions.create(
        model="local",
        messages=[{"role": "system", "content": "Summarize what the user said, do not respond to the user directly, just respond witha mental note, and do not add your opinions: " + user_input}],
        temperature = 0
    )
    print(f"DEBUG: content: {content.choices[0].message.content}")
    past_memories = memory.retrieve_memories(content.choices[0].message.content)
    context = message.copy()
    if past_memories:
        facts = " | ".join(past_memories)
        context.append({"role": "system", "content": f"Relevant past memories: {facts}"})
    else:
        context.append({"role": "system", "content": "This is the first time you are meeting the user"})
    message.append({"role": "user", "content": user_input})
    context.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model="local",
        messages=context,
        temperature = 1
    )
    assistant_message = response.choices[0].message
    print(f"DEBUG: context: {context}")
    print(f"Assistant: {assistant_message.content}")
    memory.save_memory(content.choices[0].message.content)
    message.append({"role": "assistant", "content": assistant_message.content})