import gradio as gr
from agent.chat_agent import JiraChatAgent

agent = JiraChatAgent()

def chat_fn(user_input):
    return agent.chat(user_input)

ui = gr.Interface(
    fn=chat_fn,
    inputs=gr.Textbox(label="Ask your JIRA Agent", lines=2),
    outputs=gr.Textbox(label="Agent Response", lines=8),
    title="JIRA Agent Chat",
    description="A simple Gradio UI for interacting with your JIRA agent."
)

if __name__ == "__main__":
    ui.launch()

