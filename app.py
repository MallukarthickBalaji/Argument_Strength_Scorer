import gradio as gr
import pandas as pd
from scorer.core import score_argument
from test_cases import TEST_CASES

def format_output(total_score, category_scores, suggestions):
    overall_color = "green" if total_score > 0.7 else ("orange" if total_score > 0.4 else "red")
    html_out = f"<h2>Overall Strength: <span style='color:{overall_color}'>{int(total_score*100)}%</span></h2>"
    
    # Create a nice markdown breakdown
    md_out = "### Category Breakdown\n\n"
    for cat, val in category_scores.items():
        md_out += f"- **{cat}**: {int(val*100)}%\n"
        
    md_out += "\n### Suggestions for Improvement\n\n"
    for sug in suggestions:
        md_out += f"{sug}\n"
    
    df = pd.DataFrame({
        "Category": list(category_scores.keys()),
        "Score": [val * 100 for val in category_scores.values()]
    })
        
    return html_out, df, md_out

def process_single(topic, argument):
    score, cat_scores, suggestions = score_argument(argument, topic)
    html_out, df, md_out = format_output(score, cat_scores, suggestions)
    return html_out, df, md_out

def process_comparison(topic, arg1, arg2):
    s1, c1, sug1 = score_argument(arg1, topic)
    s2, c2, sug2 = score_argument(arg2, topic)
    
    if s1 > s2:
        winner = "🏆 Argument 1 is stronger!"
    elif s2 > s1:
        winner = "🏆 Argument 2 is stronger!"
    else:
        winner = "🤝 It's a tie!"
        
    html1, df1, md1 = format_output(s1, c1, sug1)
    html2, df2, md2 = format_output(s2, c2, sug2)
    
    return winner, html1, df1, md1, html2, df2, md2

def load_example(evt: gr.SelectData):
    # This gets called when a row in the dataframe is clicked
    idx = evt.index[0]
    case = TEST_CASES[idx]
    return case["topic"], case["argument"]

# Build Gradio UI
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🧠 Argument Strength Scorer\nAnalyze the structural integrity, evidence, and logical soundness of your arguments.")
    
    with gr.Tabs():
        with gr.TabItem("Single Argument Analysis"):
            with gr.Row():
                with gr.Column(scale=1):
                    topic_input = gr.Textbox(label="Topic (Optional)", placeholder="e.g., Climate Change Action")
                    arg_input = gr.Textbox(label="Argument", lines=8, placeholder="Type your argument here...")
                    analyze_btn = gr.Button("Analyze Argument", variant="primary")
                    
                    gr.Markdown("### Examples")
                    example_df = pd.DataFrame(TEST_CASES)[["topic", "description"]]
                    examples = gr.Dataframe(value=example_df, interactive=False, headers=["Topic", "Description"])
                    examples.select(load_example, None, [topic_input, arg_input])
                
                with gr.Column(scale=1):
                    out_score = gr.HTML()
                    out_plot = gr.BarPlot(x="Category", y="Score", y_title="Score (%)", color="Category", title="Score Breakdown", tooltip=["Category", "Score"], y_lim=[0, 100])
                    out_md = gr.Markdown()
                    
            analyze_btn.click(
                process_single, 
                inputs=[topic_input, arg_input], 
                outputs=[out_score, out_plot, out_md]
            )
            
        with gr.TabItem("Compare Arguments"):
            gr.Markdown("Compare two different arguments for the same topic.")
            topic_comp = gr.Textbox(label="Topic (Optional)")
            
            with gr.Row():
                with gr.Column():
                    arg1_input = gr.Textbox(label="Argument 1", lines=6)
                with gr.Column():
                    arg2_input = gr.Textbox(label="Argument 2", lines=6)
                    
            comp_btn = gr.Button("Compare", variant="primary")
            
            winner_html = gr.Markdown("### Results will appear here...")
            
            with gr.Row():
                with gr.Column():
                    out_score1 = gr.HTML()
                    out_plot1 = gr.BarPlot(x="Category", y="Score", y_title="Score (%)", color="Category", title="Argument 1 Breakdown", y_lim=[0, 100])
                    out_md1 = gr.Markdown()
                with gr.Column():
                    out_score2 = gr.HTML()
                    out_plot2 = gr.BarPlot(x="Category", y="Score", y_title="Score (%)", color="Category", title="Argument 2 Breakdown", y_lim=[0, 100])
                    out_md2 = gr.Markdown()
                    
            comp_btn.click(
                process_comparison,
                inputs=[topic_comp, arg1_input, arg2_input],
                outputs=[winner_html, out_score1, out_plot1, out_md1, out_score2, out_plot2, out_md2]
            )

if __name__ == "__main__":
    demo.launch()
