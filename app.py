import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import os

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Project Hours Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

* { font-family: 'Inter', sans-serif !important; }

.stApp {
    background: #f0f2f6;
}
.block-container {
    padding: 1.5rem 2rem 2rem 2rem !important;
    max-width: 1300px !important;
}

/* ── Top Header Bar ── */
.top-header {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    border-radius: 16px;
    padding: 24px 32px;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 4px 20px rgba(0,0,0,0.15);
}
.header-title {
    color: white;
    font-size: 26px;
    font-weight: 700;
    margin: 0;
    letter-spacing: -0.3px;
}
.header-subtitle {
    color: rgba(255,255,255,0.55);
    font-size: 13px;
    margin-top: 4px;
}
.header-badge {
    background: rgba(255,255,255,0.1);
    border: 1px solid rgba(255,255,255,0.2);
    color: white;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 500;
}

/* ── Project Tabs / Buttons ── */
.proj-btn-row {
    display: flex;
    gap: 10px;
    margin-bottom: 20px;
    flex-wrap: wrap;
}

/* ── Metric Cards ── */
.metric-row {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 14px;
    margin-bottom: 20px;
}
.metric-card {
    background: white;
    border-radius: 12px;
    padding: 18px 20px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.08);
    border-left: 4px solid transparent;
    position: relative;
    overflow: hidden;
}
.metric-card::after {
    content: '';
    position: absolute;
    top: 0; right: 0; bottom: 0;
    width: 40%;
    background: linear-gradient(to right, transparent, rgba(0,0,0,0.02));
    pointer-events: none;
}
.m-orange { border-left-color: #FF6D00; }
.m-blue   { border-left-color: #1565C0; }
.m-green  { border-left-color: #2e7d32; }
.m-purple { border-left-color: #6a1b9a; }
.m-red    { border-left-color: #c62828; }
.metric-label {
    font-size: 11px;
    font-weight: 600;
    color: #9e9e9e;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 6px;
}
.metric-val {
    font-size: 26px;
    font-weight: 700;
    line-height: 1;
    margin-bottom: 2px;
}
.m-orange .metric-val { color: #FF6D00; }
.m-blue   .metric-val { color: #1565C0; }
.m-green  .metric-val { color: #2e7d32; }
.m-purple .metric-val { color: #6a1b9a; }
.m-red    .metric-val { color: #c62828; }
.metric-sub {
    font-size: 11px;
    color: #bdbdbd;
}

/* ── Chart Card ── */
.chart-card {
    background: white;
    border-radius: 14px;
    padding: 0;
    overflow: hidden;
    box-shadow: 0 1px 4px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}
.chart-card-header {
    padding: 16px 22px;
    border-bottom: 1px solid #f0f0f0;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.chart-card-title {
    font-size: 15px;
    font-weight: 600;
    color: #1a1a2e;
    margin: 0;
}
.chart-card-sub {
    font-size: 12px;
    color: #9e9e9e;
    margin-top: 2px;
}
.legend-pills {
    display: flex;
    gap: 10px;
}
.pill {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 12px;
    color: #555;
    background: #f5f5f5;
    padding: 4px 12px;
    border-radius: 20px;
}
.pill-dot {
    width: 8px; height: 8px;
    border-radius: 50%;
}

/* ── Dept Cards ── */
.dept-section-title {
    font-size: 12px;
    font-weight: 600;
    color: #9e9e9e;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 12px;
}
.dept-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin-bottom: 20px;
}
.dept-card {
    background: white;
    border-radius: 12px;
    padding: 16px 18px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.08);
}
.dept-icon { font-size: 22px; margin-bottom: 8px; }
.dept-name { font-size: 11px; font-weight: 600; color: #9e9e9e; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 4px; }
.dept-hrs  { font-size: 22px; font-weight: 700; margin-bottom: 8px; }
.dept-bar-bg   { background: #f0f0f0; border-radius: 4px; height: 6px; }
.dept-bar-fill { height: 6px; border-radius: 4px; }
.dept-pct  { font-size: 11px; color: #bdbdbd; margin-top: 5px; }

/* ── Info Footer ── */
.info-footer {
    background: white;
    border-radius: 12px;
    padding: 14px 20px;
    display: flex;
    gap: 24px;
    justify-content: center;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
.info-item {
    font-size: 12px;
    color: #9e9e9e;
    display: flex;
    align-items: center;
    gap: 6px;
}

/* ── Hide default streamlit stuff ── */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }
div[data-testid="stDecoration"] { display: none; }
</style>
""", unsafe_allow_html=True)

# ── Project Configuration ─────────────────────────────────────────────────────
PROJECT_CONFIG = {
    "FasTicket":       {"max_threshold": 6843, "file": "FasTicket_dataset_planned_hours.csv",     "color": "#e53935", "emoji": "🎫"},
    "Ride and Stride": {"max_threshold": 583,  "file": "Ride_and_Stride_dataset_planned_hours.csv", "color": "#1e88e5", "emoji": "🚴"},
}

# ── Data Processing (exact notebook logic) ────────────────────────────────────
@st.cache_data
def load_and_process(project_key):
    cfg = PROJECT_CONFIG[project_key]
    max_threshold = cfg["max_threshold"]

    # Try loading from same directory as app.py
    base_dir = os.path.dirname(os.path.abspath(__file__))
    fpath = os.path.join(base_dir, cfg["file"])
    df = pd.read_csv(fpath)

    df['work_date']          = pd.to_datetime(df['work_date'])
    df['project_start_date'] = pd.to_datetime(df['project_start_date'])
    df['project_end_date']   = pd.to_datetime(df['project_end_date'])

    proj_end    = df['project_end_date'].iloc[0]
    min_date    = df['work_date'].min()
    all_bdays   = pd.bdate_range(min_date, proj_end)
    day_num_map = {d: i+1 for i, d in enumerate(all_bdays)}
    total_days  = len(all_bdays)
    day_to_date = {v: k.strftime('%d %b %Y') for k, v in day_num_map.items()}

    # ── THRESHOLD ──────────────────────────────────────────────────────────────
    thresh = (
        df.groupby('work_date').agg(
            emp_count=('employee_id',   'nunique'),
            emp_names=('employee_name', lambda x: '<br>'.join(f'  • {n}' for n in sorted(x.unique())))
        ).reset_index().sort_values('work_date')
    )
    thresh['day_num']        = thresh['work_date'].map(day_num_map).astype(int)
    thresh['daily_hrs']      = thresh['emp_count'] * 8
    thresh['cumulative_raw'] = thresh['daily_hrs'].cumsum()
    if max_threshold:
        thresh['cumulative'] = thresh['cumulative_raw'].clip(upper=max_threshold)
    else:
        thresh['cumulative'] = thresh['cumulative_raw']

    # ── COMBINED (per-dept breakdown) ─────────────────────────────────────────
    dept_daily = (
        df.groupby(['work_date', 'department_category'])
          .agg(dept_spent=('spent_hours', 'sum'))
          .reset_index()
    )
    dept_pivot = dept_daily.pivot_table(
        index='work_date', columns='department_category',
        values='dept_spent', fill_value=0
    ).reset_index()
    for col in ['Design', 'Development', 'QA']:
        if col not in dept_pivot.columns:
            dept_pivot[col] = 0.0

    combined = (
        df.groupby('work_date').agg(
            daily_spent=('spent_hours',   'sum'),
            emp_count  =('employee_id',   'nunique'),
            emp_names  =('employee_name', lambda x: '<br>'.join(f'  • {n}' for n in sorted(x.unique())))
        ).reset_index().sort_values('work_date')
    )
    combined = combined.merge(dept_pivot[['work_date','Design','Development','QA']], on='work_date', how='left')
    combined['day_num']    = combined['work_date'].map(day_num_map).astype(int)
    combined['cumulative'] = combined['daily_spent'].cumsum()

    # ── PLANNED ────────────────────────────────────────────────────────────────
    planned = (
        df.groupby('work_date').agg(
            daily_planned=('planned_hours', 'sum'),
            emp_count    =('employee_id',   'nunique'),
            emp_names    =('employee_name', lambda x: '<br>'.join(f'  • {n}' for n in sorted(x.unique())))
        ).reset_index().sort_values('work_date')
    )
    planned['day_num']    = planned['work_date'].map(day_num_map).astype(int)
    planned['cumulative'] = planned['daily_planned'].cumsum()

    return thresh, combined, planned, total_days, day_to_date, max_threshold, df


def build_threshold_series(thresh, total_days, day_to_date, max_threshold):
    lookup = {int(r['day_num']): r for _, r in thresh.iterrows()}
    days, vals, tips = [], [], []
    last_cum = last_rec = None
    for d in range(1, total_days + 1):
        has = d in lookup
        if has:
            last_rec = lookup[d]
            last_cum = round(float(last_rec['cumulative']), 2)
        if last_cum is None:
            continue
        days.append(d)
        vals.append(last_cum)
        date_str = day_to_date.get(d, '')
        if has:
            capped   = max_threshold and last_rec['cumulative_raw'] >= max_threshold
            cap_note = f"<br>⚠️ <i>Capped at {max_threshold} hrs</i>" if capped else ""
            tip = (
                f"<b style='color:#FF6D00'>⚡ Threshold</b><br>"
                f"📅 <b>Day {d}</b> — {date_str}<br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"👥 Active Employees: <b>{int(last_rec['emp_count'])}</b><br>"
                f"{last_rec['emp_names']}<br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"🕐 Daily Hours: <b>{int(last_rec['emp_count'])} × 8 = {int(last_rec['daily_hrs'])} hrs</b><br>"
                f"📈 Cumulative: <b>{last_cum} hrs</b>{cap_note}"
            )
        else:
            tip = (
                f"<b style='color:#FF6D00'>⚡ Threshold</b><br>"
                f"📅 <b>Day {d}</b> — {date_str}<br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"⛔ No activity (carried forward)<br>"
                f"📈 Cumulative: <b>{last_cum} hrs</b>"
            )
        tips.append(tip)
    return days, vals, tips


def build_combined_series(combined, total_days, day_to_date):
    lookup = {int(r['day_num']): r for _, r in combined.iterrows()}
    days, vals, tips = [], [], []
    last_cum = last_rec = None
    for d in range(1, total_days + 1):
        has = d in lookup
        if has:
            last_rec = lookup[d]
            last_cum = round(float(last_rec['cumulative']), 2)
        if last_cum is None:
            continue
        days.append(d)
        vals.append(last_cum)
        date_str = day_to_date.get(d, '')
        if has:
            des = round(float(last_rec.get('Design', 0)), 2)
            dev = round(float(last_rec.get('Development', 0)), 2)
            qa  = round(float(last_rec.get('QA', 0)), 2)
            tip = (
                f"<b style='color:#1565C0'>📊 Total Spent</b><br>"
                f"📅 <b>Day {d}</b> — {date_str}<br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"👥 Active Employees: <b>{int(last_rec['emp_count'])}</b><br>"
                f"{last_rec['emp_names']}<br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"🎨 Design:      <b>{des} hrs</b><br>"
                f"💻 Development: <b>{dev} hrs</b><br>"
                f"🧪 QA:          <b>{qa} hrs</b><br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"🕐 Daily Total: <b>{round(float(last_rec['daily_spent']), 2)} hrs</b><br>"
                f"📈 Cumulative:  <b>{last_cum} hrs</b>"
            )
        else:
            tip = (
                f"<b style='color:#1565C0'>📊 Total Spent</b><br>"
                f"📅 <b>Day {d}</b> — {date_str}<br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"⛔ No activity (carried forward)<br>"
                f"📈 Cumulative: <b>{last_cum} hrs</b>"
            )
        tips.append(tip)
    return days, vals, tips


def build_planned_series(planned, total_days, day_to_date):
    lookup = {int(r['day_num']): r for _, r in planned.iterrows()}
    days, vals, tips = [], [], []
    last_cum = last_rec = None
    for d in range(1, total_days + 1):
        has = d in lookup
        if has:
            last_rec = lookup[d]
            last_cum = round(float(last_rec['cumulative']), 2)
        if last_cum is None:
            continue
        days.append(d)
        vals.append(last_cum)
        date_str = day_to_date.get(d, '')
        if has:
            tip = (
                f"<b style='color:#2E7D32'>📋 Planned Hours</b><br>"
                f"📅 <b>Day {d}</b> — {date_str}<br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"👥 Active Employees: <b>{int(last_rec['emp_count'])}</b><br>"
                f"{last_rec['emp_names']}<br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"🕐 Daily Planned: <b>{round(float(last_rec['daily_planned']), 2)} hrs</b><br>"
                f"📈 Cumulative:    <b>{last_cum} hrs</b>"
            )
        else:
            tip = (
                f"<b style='color:#2E7D32'>📋 Planned Hours</b><br>"
                f"📅 <b>Day {d}</b> — {date_str}<br>"
                f"━━━━━━━━━━━━━━━━━━<br>"
                f"⛔ No activity (carried forward)<br>"
                f"📈 Cumulative: <b>{last_cum} hrs</b>"
            )
        tips.append(tip)
    return days, vals, tips


def make_chart(thresh, combined, planned, total_days, day_to_date, max_threshold, proj_name, proj_color):
    t_days, t_vals, t_tips = build_threshold_series(thresh, total_days, day_to_date, max_threshold)
    c_days, c_vals, c_tips = build_combined_series(combined, total_days, day_to_date)
    p_days, p_vals, p_tips = build_planned_series(planned, total_days, day_to_date)

    fig = go.Figure()

    # Threshold line – dashed orange
    fig.add_trace(go.Scatter(
        x=t_days, y=t_vals,
        mode='lines',
        name=f'⚡ Threshold (Emp × 8 hrs{f", max {max_threshold}" if max_threshold else ""})',
        line=dict(color='#FF6D00', width=2.5, dash='dash'),
        text=t_tips,
        hovertemplate='%{text}<extra></extra>'
    ))

    # Total Spent line – solid blue
    fig.add_trace(go.Scatter(
        x=c_days, y=c_vals,
        mode='lines+markers',
        name='📊 Total Spent (Design + Dev + QA)',
        line=dict(color='#1565C0', width=2.5),
        marker=dict(size=5, color='#1565C0', symbol='circle'),
        text=c_tips,
        hovertemplate='%{text}<extra></extra>'
    ))

    # Planned Hours line – solid green
    fig.add_trace(go.Scatter(
        x=p_days, y=p_vals,
        mode='lines+markers',
        name='📋 Planned Hours',
        line=dict(color='#2E7D32', width=2.5),
        marker=dict(size=5, color='#2E7D32', symbol='diamond'),
        text=p_tips,
        hovertemplate='%{text}<extra></extra>'
    ))

    shapes, annotations = [], []
    if max_threshold:
        shapes.append(dict(
            type='line', x0=0, x1=total_days+2,
            y0=max_threshold, y1=max_threshold,
            line=dict(color='#FF6D00', width=1, dash='dot')
        ))
        annotations.append(dict(
            x=total_days+1, y=max_threshold,
            xanchor='right', yanchor='bottom',
            text=f'Max Threshold: {max_threshold} hrs',
            showarrow=False,
            font=dict(color='#FF6D00', size=11, family='Inter, Arial')
        ))

    t_final = t_vals[-1] if t_vals else 0
    c_final = c_vals[-1] if c_vals else 0
    p_final = p_vals[-1] if p_vals else 0
    y_top   = max(t_final, c_final, p_final, max_threshold or 0) * 1.1

    fig.update_layout(
        paper_bgcolor='white',
        plot_bgcolor='white',
        font=dict(family='Inter, Arial', size=12, color='#555'),
        margin=dict(l=65, r=20, t=20, b=60),
        height=460,
        xaxis=dict(
            title=dict(text='Working Day (Weekends Excluded)', font=dict(size=12, color='#888')),
            showgrid=True, gridcolor='#f5f5f5', gridwidth=1,
            tickmode='linear', dtick=10 if total_days > 60 else 5,
            range=[0, total_days+3], zeroline=False,
            linecolor='#e0e0e0', tickcolor='#e0e0e0',
            tickfont=dict(color='#888', size=11)
        ),
        yaxis=dict(
            title=dict(text='Cumulative Hours', font=dict(size=12, color='#888')),
            showgrid=True, gridcolor='#f5f5f5', gridwidth=1,
            zeroline=False, range=[0, y_top],
            linecolor='#e0e0e0', tickcolor='#e0e0e0',
            tickfont=dict(color='#888', size=11)
        ),
        legend=dict(
            orientation='h', yanchor='bottom', y=1.02,
            xanchor='right', x=1,
            font=dict(size=12, color='#444'),
            bgcolor='rgba(0,0,0,0)',
            bordercolor='rgba(0,0,0,0)'
        ),
        hoverlabel=dict(
            bgcolor='white',
            bordercolor='#e0e0e0',
            font=dict(size=13, family='Inter, Arial', color='#333'),
            align='left'
        ),
        hovermode='closest',
        shapes=shapes,
        annotations=annotations,
    )
    return fig, t_final, c_final, p_final


# ── TOP HEADER ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="top-header">
  <div>
    <div class="header-title">📊 Project Hours Dashboard</div>
    <div class="header-subtitle">Cumulative spent vs threshold vs planned — all projects</div>
  </div>
  <div class="header-badge">2 Projects</div>
</div>
""", unsafe_allow_html=True)

# ── PROJECT SELECTOR ──────────────────────────────────────────────────────────
if 'selected_project' not in st.session_state:
    st.session_state.selected_project = "FasTicket"

cols = st.columns(len(PROJECT_CONFIG))
for i, (pname, pcfg) in enumerate(PROJECT_CONFIG.items()):
    with cols[i]:
        is_active = st.session_state.selected_project == pname
        btn_style = f"""
            background: {pcfg['color'] if is_active else 'white'};
            color: {'white' if is_active else '#555'};
            border: 2px solid {pcfg['color']};
            border-radius: 10px;
            padding: 10px 16px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            text-align: center;
            box-shadow: {'0 4px 12px ' + pcfg['color'] + '44' if is_active else '0 1px 4px rgba(0,0,0,0.08)'};
            transition: all 0.2s;
        """
        if st.button(f"{pcfg['emoji']} {pname}", key=f"btn_{pname}", use_container_width=True):
            st.session_state.selected_project = pname
            st.rerun()

st.markdown("<div style='margin-bottom:8px'></div>", unsafe_allow_html=True)

# ── LOAD DATA FOR SELECTED PROJECT ───────────────────────────────────────────
proj_key = st.session_state.selected_project
cfg      = PROJECT_CONFIG[proj_key]

try:
    thresh, combined, planned, total_days, day_to_date, max_thr, df_raw = load_and_process(proj_key)

    t_final   = round(float(thresh['cumulative'].iloc[-1]), 2)
    c_final   = round(float(combined['cumulative'].iloc[-1]), 2)
    p_final   = round(float(planned['cumulative'].iloc[-1]), 2)
    util_pct  = round((c_final / t_final * 100), 1) if t_final > 0 else 0
    cap_label = f"{max_thr} hrs" if max_thr else f"{t_final} hrs (no cap)"

    des_total = round(float(combined['Design'].sum()), 2)
    dev_total = round(float(combined['Development'].sum()), 2)
    qa_total  = round(float(combined['QA'].sum()), 2)
    dept_sum  = des_total + dev_total + qa_total

    proj_display = df_raw['project_name'].iloc[0] if 'project_name' in df_raw.columns else proj_key
    date_range   = f"{df_raw['work_date'].min().strftime('%d %b %Y')} → {pd.to_datetime(df_raw['project_end_date'].iloc[0]).strftime('%d %b %Y')}"

    # ── METRIC CARDS ──────────────────────────────────────────────────────────
    m1, m2, m3, m4, m5 = st.columns(5)
    with m1:
        st.markdown(f"""<div class="metric-card m-orange">
            <div class="metric-label">Max Threshold</div>
            <div class="metric-val">{max_thr if max_thr else '—'}</div>
            <div class="metric-sub">{'hrs allocated' if max_thr else 'No cap set'}</div>
        </div>""", unsafe_allow_html=True)
    with m2:
        st.markdown(f"""<div class="metric-card m-blue">
            <div class="metric-label">Total Spent</div>
            <div class="metric-val">{c_final}</div>
            <div class="metric-sub">cumulative hours</div>
        </div>""", unsafe_allow_html=True)
    with m3:
        st.markdown(f"""<div class="metric-card m-green">
            <div class="metric-label">Planned Hours</div>
            <div class="metric-val">{p_final}</div>
            <div class="metric-sub">cumulative planned</div>
        </div>""", unsafe_allow_html=True)
    with m4:
        util_color = "m-green" if util_pct <= 85 else ("m-orange" if util_pct <= 100 else "m-red")
        st.markdown(f"""<div class="metric-card {util_color}">
            <div class="metric-label">Utilisation</div>
            <div class="metric-val">{util_pct}%</div>
            <div class="metric-sub">of threshold used</div>
        </div>""", unsafe_allow_html=True)
    with m5:
        st.markdown(f"""<div class="metric-card m-purple">
            <div class="metric-label">Working Days</div>
            <div class="metric-val">{total_days}</div>
            <div class="metric-sub">{date_range}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<div style='margin-bottom:6px'></div>", unsafe_allow_html=True)

    # ── CHART CARD ────────────────────────────────────────────────────────────
    st.markdown(f"""
    <div class="chart-card">
      <div class="chart-card-header">
        <div>
          <div class="chart-card-title">📈 {proj_display} — Cumulative Spent Hours</div>
          <div class="chart-card-sub">Weekends excluded &nbsp;·&nbsp; Hover any point for daily details</div>
        </div>
        <div class="legend-pills">
          <div class="pill"><div class="pill-dot" style="background:#FF6D00;border:2px dashed #FF6D00;background:transparent"></div> Threshold</div>
          <div class="pill"><div class="pill-dot" style="background:#1565C0"></div> Total Spent</div>
          <div class="pill"><div class="pill-dot" style="background:#2E7D32"></div> Planned</div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    fig, _, _, _ = make_chart(thresh, combined, planned, total_days, day_to_date, max_thr, proj_display, cfg['color'])
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # ── DEPT BREAKDOWN ────────────────────────────────────────────────────────
    st.markdown('<div class="dept-section-title">Department Breakdown</div>', unsafe_allow_html=True)

    d1, d2, d3 = st.columns(3)
    des_pct = round(des_total / dept_sum * 100, 1) if dept_sum else 0
    dev_pct = round(dev_total / dept_sum * 100, 1) if dept_sum else 0
    qa_pct  = round(qa_total  / dept_sum * 100, 1) if dept_sum else 0

    with d1:
        st.markdown(f"""<div class="dept-card">
            <div class="dept-icon">🎨</div>
            <div class="dept-name">Design</div>
            <div class="dept-hrs" style="color:#e91e63">{des_total} hrs</div>
            <div class="dept-bar-bg"><div class="dept-bar-fill" style="width:{des_pct}%;background:#e91e63"></div></div>
            <div class="dept-pct">{des_pct}% of total spent</div>
        </div>""", unsafe_allow_html=True)
    with d2:
        st.markdown(f"""<div class="dept-card">
            <div class="dept-icon">💻</div>
            <div class="dept-name">Development</div>
            <div class="dept-hrs" style="color:#1565C0">{dev_total} hrs</div>
            <div class="dept-bar-bg"><div class="dept-bar-fill" style="width:{dev_pct}%;background:#1565C0"></div></div>
            <div class="dept-pct">{dev_pct}% of total spent</div>
        </div>""", unsafe_allow_html=True)
    with d3:
        st.markdown(f"""<div class="dept-card">
            <div class="dept-icon">🧪</div>
            <div class="dept-name">QA</div>
            <div class="dept-hrs" style="color:#2e7d32">{qa_total} hrs</div>
            <div class="dept-bar-bg"><div class="dept-bar-fill" style="width:{qa_pct}%;background:#2e7d32"></div></div>
            <div class="dept-pct">{qa_pct}% of total spent</div>
        </div>""", unsafe_allow_html=True)

except FileNotFoundError:
    st.error(f"❌ CSV file not found: `{cfg['file']}`  \nPlace all 4 CSV files in the **same folder** as `app.py`")
except Exception as e:
    st.error(f"❌ Error: {e}")
    import traceback; st.code(traceback.format_exc())

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="info-footer">
  <div class="info-item">⚡ Threshold = Active Employees × 8 hrs/day</div>
  <div class="info-item">📋 Planned = Cumulative Planned Hours</div>
  <div class="info-item">📅 Weekends excluded from working day count</div>
  <div class="info-item">💡 Hover chart points for employee & dept details</div>
</div>
""", unsafe_allow_html=True)
