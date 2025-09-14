import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


client = OpenAI()

#Backend : Python
def echo(message, history):

    completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "system", "content": "You are a helpful llm teacher."},
    {
            "role": "user",
        "content": message
    }
    ]
)
    return completion.choices[0].message.content

#Frontend : Gradio
demo = gr.ChatInterface(fn=echo, type="messages", examples=["i want to learn llm", "hola","Bahubali"], title="LLM Teacher")
demo.launch()