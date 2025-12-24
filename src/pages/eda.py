import streamlit as st
import plotly.express as px
from src.ui_components import card, agent_response_card
from src.agents.eda_agent import EdaAgent

def show():
    st.markdown("<h1>📈 Automated EDA</h1>", unsafe_allow_html=True)
    
    if 'dataset' not in st.session_state:
        st.warning("No dataset found.")
        return

    df = st.session_state['dataset']
    
    if st.button("🤖 Generate Insights", type="primary"):
        agent = EdaAgent()
        with st.spinner("Analyzing patterns..."):
            context = {
                "summary": st.session_state.get('data_summary', ''),
                "columns": list(df.columns)
            }
            response = agent.run(context)
        
        agent_response_card("EDA Agent", response)
        
        # Dynamic Plotting
        plots = response.get('plots', [])
        if plots:
            st.markdown("### 📊 Generated Visualizations")
            for p in plots:
                try:
                    st.subheader(p.get('title', 'Untitled Chart'))
                    
                    # Detailed EDA Explanation
                    explanation = p.get('explanation', p.get('reason', ''))
                    if explanation:
                        st.info(f"**💡 Insight:** {explanation}")
                        
                    chart_type = p.get('type')
                    x = p.get('x')
                    y = p.get('y')
                    color = p.get('color')
                    
                    # Fix: Handle case where AI returns list instead of string for column names
                    if isinstance(x, list) and len(x) > 0: x = x[0]
                    if isinstance(y, list) and len(y) > 0: y = y[0]
                    if isinstance(color, list) and len(color) > 0: color = color[0]
                    
                    # Validate columns (skip validation for correlation, heatmap)
                    if chart_type not in ['correlation', 'heatmap'] and x and x not in df.columns: continue
                    
                    # Auto-color logic: If no specific color group is asked, use the X-axis to vary colors (for categorical visuals)
                    # This prevents boring single-color graphs
                    if not color and chart_type in ['bar', 'box', 'histogram', 'count']:
                        # Check if high cardinality (don't color if > 20 categories to avoid rainbow mess)
                        if df[x].nunique() < 20:
                            color = x

                    fig = None
                    if chart_type == 'histogram':
                        fig = px.histogram(df, x=x, color=color, title=p['title'], template="plotly_dark")
                    elif chart_type == 'count':
                        fig = px.histogram(df, x=x, color=color, title=p['title'], template="plotly_dark")
                    elif chart_type == 'scatter':
                        fig = px.scatter(df, x=x, y=y, color=color, title=p['title'], template="plotly_dark")
                    elif chart_type == 'bar':
                        if y:
                            fig = px.bar(df, x=x, y=y, color=color, title=p['title'], template="plotly_dark")
                        else:
                            fig = px.histogram(df, x=x, color=color, title=p['title'], template="plotly_dark")
                    elif chart_type == 'box':
                        fig = px.box(df, x=x, y=y, color=color, title=p['title'], template="plotly_dark")
                    elif chart_type == 'line':
                        fig = px.line(df, x=x, y=y, color=color, title=p['title'], template="plotly_dark")
                    elif chart_type in ['correlation', 'heatmap']:
                        numeric_df = df.select_dtypes(include=['number'])
                        if not numeric_df.empty:
                            corr = numeric_df.corr()
                            fig = px.imshow(corr, text_auto=True, title=p['title'], color_continuous_scale='RdBu_r', template="plotly_dark")
                        else:
                            st.warning("Not enough numeric columns for correlation heatmap.")

                    if fig:
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        pass # Warning handled above
                        
                except Exception as e:
                    st.error(f"Error plotting {p.get('title')}: {e}")
