import gradio as gr
import requests

API_URL = "http://127.0.0.1:8000"


def upload_files(csv_file, text_file):
    files = {}
    if csv_file is not None:
        files["csv_file"] = open(csv_file.name, "rb")
    if text_file is not None:
        files["text_file"] = open(text_file.name, "rb")

    if not files:
        return "⚠️ Please upload at least one file."

    try:
        response = requests.post(f"{API_URL}/upload", files=files)
        if response.status_code == 200:
            return "🟢 System Ready: Data Processed"
        return f"🔴 Server Error: {response.text}"
    except Exception as e:
        return f"🔴 Connection Error: {str(e)}"


def ask_agent(message, history):
    if not message.strip():
        return ""

    try:
        response = requests.post(
            f"{API_URL}/query", data={"question": message}
        )
        if response.status_code == 200:
            return response.json().get("answer", "No response received.")
        else:
            return f"⚠️ Error: {response.json().get('error', 'Request failed.')}"
    except Exception as e:
        return f"❌ Server Connection Error: {str(e)}"


# Custom CSS for SaaS / Enterprise Dashboard Look
custom_css = """
/* Font & Global Background */
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

* { font-family: 'Plus Jakarta Sans', sans-serif !important; }
.gradio-container { background-color: #0b0f19 !important; color: #f3f4f6 !important; }

/* Dashboard Header */
#brand-header {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    padding: 18px 25px;
    border-radius: 12px;
    border: 1px solid #334155;
    margin-bottom: 15px;
}
#brand-header h1 { color: #38bdf8; font-size: 26px; font-weight: 700; margin: 0; }
#brand-header p { color: #94a3b8; font-size: 13px; margin-top: 4px; }

/* Sidebar Cards */
.sidebar-card {
    background: #1e293b !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
    padding: 15px !important;
}

/* Custom Buttons */
button.primary-btn {
    background: linear-gradient(90deg, #0284c7, #2563eb) !important;
    border: none !important;
    color: white !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    transition: all 0.3s ease !important;
}
button.primary-btn:hover {
    box-shadow: 0 0 15px rgba(37, 99, 235, 0.4) !important;
    transform: translateY(-1px);
}

/* Stats Pill */
.kpi-pill {
    background: #1e293b;
    border: 1px solid #334155;
    padding: 10px 15px;
    border-radius: 8px;
    text-align: center;
}
.kpi-val { font-size: 16px; font-weight: 700; color: #38bdf8; }
.kpi-lbl { font-size: 11px; color: #94a3b8; text-transform: uppercase; }
"""

# Professional Theme Configuration
theme = gr.themes.Monochrome(
    primary_hue="sky",
    neutral_hue="slate",
    radius_size="md",
)

with gr.Blocks(theme=theme, css=custom_css, title="FinSight AI Platform") as demo:

    # Header Bar
    with gr.Row(elem_id="brand-header"):
        with gr.Column(scale=3):
            gr.Markdown(
                """
                # 💎 FinSight AI
                **Enterprise Financial Analytics & RAG Intelligence Platform**
                """
            )
        with gr.Column(scale=1, min_width=150):
            gr.Markdown(
                """
                <div class="kpi-pill">
                    <div class="kpi-val">v2.4 Pro</div>
                    <div class="kpi-lbl">Engine Status: Online</div>
                </div>
                """,
                sanitize_html=False,
            )

    # Main Layout Split
    with gr.Row():

        # Left Column: Data & Controls (Sidebar Style)
        with gr.Column(scale=1, min_width=300, elem_classes=["sidebar-card"]):
            gr.Markdown("### ⚙️ Data Pipeline")

            with gr.Group():
                csv_input = gr.File(
                    label="1. Financial Metrics (.CSV)", file_types=[".csv"]
                )
                text_input = gr.File(
                    label="2. Narrative Report (.TXT)", file_types=[".txt"]
                )

            upload_btn = gr.Button(
                "⚡ Sync & Process Data",
                variant="primary",
                elem_classes=["primary-btn"],
            )

            upload_status = gr.Textbox(
                label="Pipeline Status",
                interactive=False,
                value="Awaiting files...",
                lines=1,
            )

            gr.Markdown(
                """
                ---
                **🔒 Enterprise Features Active:**
                * Auto-Schema CSV Parser
                * Vector Semantic Search
                * Multi-Agent Orchestrator
                """
            )

        # Right Column: Chat Dashboard
        with gr.Column(scale=3):
            gr.Markdown("### 📊 Interactive Financial Copilot")

            # Native Chat Interface integrated seamlessly
            chat_interface = gr.ChatInterface(
                fn=ask_agent,
                textbox=gr.Textbox(
                    placeholder="Ask about revenue trends, risk factors, or strategic decisions...",
                    container=False,
                    scale=7,
                ),
                examples=[
                    "What was the primary revenue driver according to the text report?",
                    "Why is management prioritizing Accessories over Laptops?",
                    "Compare sales growth and give me the strategic outlook notes.",
                ],
            )

    # Event Bindings
    upload_btn.click(
        upload_files, inputs=[csv_input, text_input], outputs=[upload_status]
    )
if __name__ == "__main__":
    demo.launch(
        server_port=7895,
        share=True,
        theme=theme,
        css=custom_css
    )