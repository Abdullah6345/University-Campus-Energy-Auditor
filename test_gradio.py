
import gradio as gr

def calculate(building, units):
    return f"{building} consumes {units} kWh electricity daily."

demo = gr.Interface(
    fn=calculate,
    inputs=[
        gr.Dropdown(
            ["Engineering Block", "Computer Lab", "Library", "Hostel"],
            label="Select Building"
        ),
        gr.Slider(0, 1000, value=300, label="Daily Units")
    ],
    outputs="text",
    title="University Energy Auditor"
)

demo.launch()