import gradio as gr

from utils.data import element_lookup
from utils.generator import generate_element_info
from utils.ui import build_table
from utils.ai import generate_fact


def element_clicked(symbol):

    element = element_lookup[symbol]

    return (
        generate_element_info(element),
        symbol,
        gr.update(visible=True),
        ""
    )


def ai_clicked(symbol):

    element = element_lookup[symbol]

    fact = generate_fact(element)

    print(fact)   # Check your terminal logs

    return fact


css = """
button {
    width: 34px !important;
    height: 34px !important;
    min-width: 34px !important;
    min-height: 34px !important;

    padding: 0 !important;
    border-radius: 6px !important;

    background: #e8b4bc !important;
    border: none !important;
    color: #6b3040 !important;

    font-size: 18px !important;
    font-weight: 600 !important;

    transition: background 0.15s, transform 0.1s !important;
}

button:hover {
    background: #d9949f !important;
    transform: translateY(-1px) !important;
}

.gradio-container {
    background: #edecea !important;
}

/* AI button only */
#ai-button {
    width: 300px !important;
    min-width: 300px !important;
    height: 45px !important;
    font-size: 16px !important;
}
"""


with gr.Blocks(title="PERIODIC TABLE", css=css) as demo:

    gr.Markdown("""
# 🧪 PERIODIC TABLE

Click an element to view its information.
Then click **Generate AI Fact** for something interesting!
""")

    selected_symbol = gr.State()

    # Create components without rendering them yet
    output = gr.Markdown(render=False)

    ai_button = gr.Button(
        "✨ Generate AI Fact",
        visible=False,
        variant="primary",
        elem_id="ai-button",
        render=False,
    )

    ai_output = gr.Markdown(render=False)

    # Render the periodic table first
    build_table(
        click_fn=element_clicked,
        outputs=[
            output,
            selected_symbol,
            ai_button,
            ai_output,
        ],
    )

    gr.Markdown("---")

    gr.Markdown("## 📖 Element Information")
    output.render()

    ai_button.render()

    ai_output.render()

    ai_button.click(
        fn=ai_clicked,
        inputs=selected_symbol,
        outputs=ai_output,
    )


if __name__ == "__main__":
    demo.launch()