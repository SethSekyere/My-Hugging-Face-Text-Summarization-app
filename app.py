from transformers import pipeline
import gradio as gr

# Load pretrained summarization model
model = pipeline("summarization", model="facebook/bart-large-cnn", framework="pt")


# Prediction function
def predict(prompt):
    if not prompt.strip():
        return "Please enter some text to summarize."

    summary = model(prompt, max_length=130, min_length=30, do_sample=False)[0][
        "summary_text"
    ]

    return summary


# Build Gradio interface
with gr.Blocks() as demo:

    gr.Markdown("# Text Summarization App")
    gr.Markdown("Enter text below to generate a summary.")

    textbox = gr.Textbox(
        placeholder="Enter text to summarize...", lines=6, label="Input Text"
    )

    summarize_button = gr.Button("Summarize")

    output = gr.Textbox(label="Generated Summary", lines=4)

    # Register the click event INSIDE Blocks
    summarize_button.click(fn=predict, inputs=textbox, outputs=output)

demo.launch()