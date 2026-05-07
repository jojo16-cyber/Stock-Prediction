import streamlit as st

# Set page configuration to wide layout
st.set_page_config(page_title="Stock Prediction Analysis", layout="wide", initial_sidebar_state="collapsed")

# Enhanced Custom CSS to FORCE light theme and match your HTML exactly
custom_css = """
<style>
    /* 1. FORCE STREAMLIT BACKGROUND TO BE YOUR LIGHT GRADIENT */
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(120deg, #d6eaf8, #f5eef8, #e8f8f5) !important;
    }

    /* 2. HIDE STREAMLIT DEFAULT TOP BAR AND MENU */
    header [data-testid="stToolbar"] {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* 3. REMOVE IRRITATING STREAMLIT BORDERS/PADDING */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 4rem;
        padding-left: 2rem;
        padding-right: 2rem;
        max-width: 1300px !important;
    }
    div[data-testid="stVerticalBlock"] > div {
        border: none !important;
        box-shadow: none !important;
        background: transparent !important;
    }

    /* 4. YOUR EXACT ORIGINAL CSS STYLES */
    :root {
        --primary-color: #4a235a;
        --secondary-color: #1f618d;
        --accent-color: #d68910;
        --bg-color: #eaf2f8;
        --card-bg: #f4ecf7;
        --text-color: #333333;
        --success-color: #27ae60;
        --danger-color: #e74c3c;
    }

    /* FORCE dark text so it doesn't inherit Streamlit's white dark-mode text */
    p, li, span, strong, td {
        color: var(--text-color) !important;
    }

    .custom-header {
        background: linear-gradient(90deg, #5b2c6f, #2874a6);
        color: #fdf2ff;
        padding: 28px 40px;
        border-radius: 18px;
        margin-bottom: 30px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .custom-header h1 { margin: 0; font-size: 30px; color: #fdf2ff !important;}
    .custom-header p { margin: 5px 0 0 0; opacity: 0.95; font-size: 22px; font-weight: bold; letter-spacing: 0.5px; color: #fdf2ff !important;}

    .custom-card {
        background: linear-gradient(145deg, #fcf3cf, #e8daef) !important;
        border-radius: 18px;
        padding: 25px;
        margin-bottom: 25px;
        box-shadow: 0 6px 12px rgba(0,0,0,0.08);
    }
    .custom-card h2 {
        color: var(--primary-color) !important;
        margin-top: 0;
        border-bottom: 2px solid var(--bg-color);
        padding-bottom: 10px;
        font-size: 20px;
    }

    .custom-table {
        width: 100%;
        border-collapse: separate; border-spacing: 0; overflow: hidden;
        margin-top: 15px;
        font-size: 14px;
        background: transparent !important;
    }
    .custom-table th, .custom-table td {
        padding: 12px 15px;
        text-align: left;
        border-bottom: 1px solid #e0e0e0;
    }
    .custom-table th {
        background: linear-gradient(90deg, var(--secondary-color), var(--primary-color)) !important;
        color: #fdf2ff !important;
        font-weight: 600;
    }
    .custom-table tr:hover {
        background-color: #d4e6f1;
        transition: 0.2s ease;
    }

    .text-success { color: var(--success-color) !important; font-weight: bold; }
    .text-danger { color: var(--danger-color) !important; font-weight: bold; }
    .text-warning { color: #f39c12 !important; font-weight: bold; }

    .conclusion-box {
        background: linear-gradient(135deg, #d6eaf8, #d5f5e3) !important;
        border-left: 8px solid var(--accent-color); border-radius: 14px;
        padding: 15px 20px;
        margin-top: 15px;
    }
</style>
"""

# Inject CSS
st.markdown(custom_css, unsafe_allow_html=True)

# --- HEADER ---
st.markdown("""
<div class="custom-header">
    <h1>Nifty 50 Stock Price Prediction Analysis</h1>
    <p>Name: J.Solmon Joseph | Roll Number: 23115046</p>
</div>
""", unsafe_allow_html=True)

# --- CONCLUSION BOX ---
st.markdown("""
<div class="custom-card">
    <h2>Final Conclusions & Recommendations</h2>
    <div class="conclusion-box">
        <p><strong>Best Model by R² Score:</strong> Stacking (0.9847)</p>
        <p><strong>Best Model by Directional Accuracy:</strong> Linear (53.93%)</p>
        <p><strong>Most Robust Model (Lowest Variance):</strong> Stacking</p>
        <br>
        <p><em>Note: High R² combined with ~53% Directional Accuracy indicates the model successfully captures the overall magnitude and trend of the market, but daily precise direction remains statistically difficult to predict.</em></p>
    </div>
</div>
""", unsafe_allow_html=True)

# --- AVERAGE PERFORMANCE TABLE ---
st.markdown("""
<div class="custom-card">
    <h2>Average Performance Across All Splits</h2>
    <table class="custom-table">
        <thead>
            <tr>
                <th>Model</th>
                <th>MAE</th>
                <th>RMSE</th>
                <th>MAPE (%)</th>
                <th>R² Score</th>
                <th>Dir. Accuracy (%)</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Stacking</strong></td>
                <td>119.87</td>
                <td>162.29</td>
                <td>0.85</td>
                <td class="text-success">0.9847</td>
                <td class="text-warning">53.68</td>
            </tr>
            <tr>
                <td><strong>Linear</strong></td>
                <td>120.04</td>
                <td>162.37</td>
                <td>0.85</td>
                <td class="text-success">0.9846</td>
                <td class="text-warning">53.93</td>
            </tr>
            <tr>
                <td><strong>Lasso</strong></td>
                <td>175.77</td>
                <td>236.14</td>
                <td>1.24</td>
                <td class="text-success">0.9645</td>
                <td>52.68</td>
            </tr>
            <tr>
                <td><strong>Ridge</strong></td>
                <td>177.68</td>
                <td>242.23</td>
                <td>1.26</td>
                <td class="text-success">0.9609</td>
                <td>52.80</td>
            </tr>
            <tr>
                <td><strong>GRU</strong></td>
                <td>371.72</td>
                <td>459.23</td>
                <td>2.50</td>
                <td class="text-success">0.8517</td>
                <td>51.17</td>
            </tr>
            <tr>
                <td><strong>LSTM</strong></td>
                <td>758.67</td>
                <td>887.33</td>
                <td>4.73</td>
                <td class="text-success">0.6458</td>
                <td>48.51</td>
            </tr>
            <tr>
                <td><strong>RandomForest</strong></td>
                <td>1826.76</td>
                <td>2246.53</td>
                <td>10.83</td>
                <td class="text-danger">-1.5508</td>
                <td>47.58</td>
            </tr>
            <tr>
                <td><strong>ARIMA</strong></td>
                <td>2101.85</td>
                <td>2505.74</td>
                <td>13.42</td>
                <td class="text-danger">-1.9313</td>
                <td class="text-danger">4.56</td>
            </tr>
            <tr>
                <td><strong>LightGBM</strong></td>
                <td>2345.45</td>
                <td>2713.35</td>
                <td>14.10</td>
                <td class="text-danger">-2.8329</td>
                <td>38.11</td>
            </tr>
            <tr>
                <td><strong>XGBoost</strong></td>
                <td>2391.03</td>
                <td>2758.05</td>
                <td>14.40</td>
                <td class="text-danger">-2.9472</td>
                <td>43.25</td>
            </tr>
        </tbody>
    </table>
</div>
""", unsafe_allow_html=True)

# --- SIDE BY SIDE GRIDS (ROBUSTNESS & SPLITS) ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="custom-card">
        <h2>Robustness Analysis (Std Dev)</h2>
        <p style="font-size: 13px; color: gray; margin-top:0;">*Lower is better. Indicates consistency across different market regimes.</p>
        <table class="custom-table">
            <thead>
                <tr>
                    <th>Model</th>
                    <th>R² Std Dev</th>
                    <th>DA Std Dev</th>
                </tr>
            </thead>
            <tbody>
                <tr><td><strong>Stacking</strong></td><td>0.0112</td><td>1.32</td></tr>
                <tr><td><strong>Linear</strong></td><td>0.0114</td><td>1.16</td></tr>
                <tr><td><strong>Lasso</strong></td><td>0.0305</td><td>2.07</td></tr>
                <tr><td><strong>Ridge</strong></td><td>0.0365</td><td>2.99</td></tr>
                <tr><td><strong>GRU</strong></td><td>0.1371</td><td>1.65</td></tr>
                <tr><td><strong>LSTM</strong></td><td>0.1457</td><td>2.70</td></tr>
                <tr><td><strong>XGBoost</strong></td><td class="text-danger">4.2204</td><td class="text-danger">5.36</td></tr>
            </tbody>
        </table>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="custom-card">
        <h2>Directional Accuracy per Split</h2>
        <table class="custom-table">
            <thead>
                <tr>
                    <th>Model</th>
                    <th>Split 1</th>
                    <th>Split 2</th>
                    <th>Split 3</th>
                    <th>Split 4</th>
                </tr>
            </thead>
            <tbody>
                <tr><td><strong>Linear</strong></td><td>53.1</td><td>53.4</td><td>53.5</td><td class="text-success">55.7</td></tr>
                <tr><td><strong>Stacking</strong></td><td>53.1</td><td>53.0</td><td>53.5</td><td>53.1</td></tr>
                <tr><td><strong>Ridge</strong></td><td>50.4</td><td>51.6</td><td class="text-success">57.2</td><td>52.0</td></tr>
                <tr><td><strong>GRU</strong></td><td>50.7</td><td>52.4</td><td>49.0</td><td>52.6</td></tr>
                <tr><td><strong>LSTM</strong></td><td>48.0</td><td>52.1</td><td>45.6</td><td>48.3</td></tr>
                <tr><td><strong>ARIMA</strong></td><td class="text-danger">2.7</td><td class="text-danger">5.0</td><td class="text-danger">5.3</td><td class="text-danger">5.3</td></tr>
            </tbody>
        </table>
    </div>
    """, unsafe_allow_html=True)