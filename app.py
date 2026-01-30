import gradio as gr
from ai_engine import answer_question, summarize_text
from pdf_utils import extract_text_from_pdf

def process(pdf_url, question):
    text = extract_text_from_pdf(pdf_url)
    answer = answer_question(question, text)
    return answer

demo = gr.Interface(
    fn=process,
    inputs=[
        gr.Textbox(label="PDF URL"),
        gr.Textbox(label="Ask a question")
    ],
    outputs="text",
    title="Research Paper AI Assistant"
)

demo.launch()
