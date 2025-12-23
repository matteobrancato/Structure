import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import json

# Page config
st.set_page_config(
    page_title="Team Resource Dashboard",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .bu-header {
        background: linear-gradient(90deg, #1f77b4 0%, #2ca02c 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    .employee-card {
        background: white;
        border: 2px solid #e0e0e0;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'employees' not in st.session_state:
    st.session_state.employees = [
        {"id": 1, "name": "Oleksandr Hannenko", "role": "Lead", "bu": "Leadership", "allocation": {"Leadership": 100}},
        {"id": 2, "name": "Kateryna Koliieva", "role": "Key AQA", "bu": "QA Team", "allocation": {"QA Team": 100}},
        {"id": 3, "name": "Lalit Kumar", "role": "Lead", "bu": "Leadership", "allocation": {"Leadership": 100}},
        {"id": 4, "name": "Viktoriia Ivanova", "role": "Key AQA", "bu": "QA Team", "allocation": {"QA Team": 100}},
        {"id": 5, "name": "Niveidha G-R", "role": "Key AQA", "bu": "QA Team", "allocation": {"QA Team": 100}},
        {"id": 6, "name": "Shyamasundar Mohapatra", "role": "Key AQA", "bu": "QA Team", "allocation": {"QA Team": 100}},
        {"id": 7, "name": "Deepak Pruthi", "role": "Key AQA", "bu": "QA Team", "allocation": {"QA Team": 100}},
    ]

if 'business_units' not in st.session_state:
    st.session_state.business_units = ["Leadership", "QA Team", "Development", "Infrastructure"]

if 'tasks' not in st.session_state:
    st.session_state.tasks = [
        {"id": 1, "name": "Test Automation", "bu": "QA Team", "status": "Active"},
        {"id": 2, "name": "API Testing", "bu": "QA Team", "status": "Active"},
        {"id": 3, "name": "Performance Testing", "bu": "QA Team", "status": "Active"},
        {"id": 4, "name": "Team Management", "bu": "Leadership", "status": "Active"},
    ]

if 'next_employee_id' not in st.session_state:
    st.session_state.next_employee_id = 8

if 'next_task_id' not in st.session_state:
    st.session_state.next_task_id = 5

# Utility functions
def add_employee(name, role, bu):
    new_employee = {
        "id": st.session_state.next_employee_id,
        "name": name,
        "role": role,
        "bu": bu,
        "allocation": {bu: 100}
    }
    st.session_state.employees.append(new_employee)
    st.session_state.next_employee_id += 1

def remove_employee(employee_id):
    st.session_state.employees = [e for e in st.session_state.employees if e["id"] != employee_id]

def update_allocation(employee_id, allocations):
    for emp in st.session_state.employees:
        if emp["id"] == employee_id:
            emp["allocation"] = allocations
            break

def add_bu(bu_name):
    if bu_name and bu_name not in st.session_state.business_units:
        st.session_state.business_units.append(bu_name)

def add_task(name, bu):
    new_task = {
        "id": st.session_state.next_task_id,
        "name": name,
        "bu": bu,
        "status": "Active"
    }
    st.session_state.tasks.append(new_task)
    st.session_state.next_task_id += 1

def remove_task(task_id):
    st.session_state.tasks = [t for t in st.session_state.tasks if t["id"] != task_id]

# Header
st.markdown('<h1 class="main-header">🎯 Team Resource Management Dashboard</h1>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Gestione Dashboard")
    
    tab1, tab2, tab3 = st.tabs(["👥 Persone", "🏢 BU", "📋 Task"])
    
    # Tab 1: Aggiungi Employee
    with tab1:
        st.subheader("Aggiungi Risorsa")
        with st.form("add_employee_form"):
            new_name = st.text_input("Nome")
            new_role = st.selectbox("Ruolo", ["Lead", "Key AQA", "AQA", "Developer", "Manager", "Analyst"])
            new_bu = st.selectbox("Business Unit", st.session_state.business_units)
            is_temporary = st.checkbox("Risorsa Temporanea")
            
            if st.form_submit_button("➕ Aggiungi Risorsa"):
                if new_name:
                    role_label = f"{new_role} (Temp)" if is_temporary else new_role
                    add_employee(new_name, role_label, new_bu)
                    st.success(f"✅ {new_name} aggiunto!")
                    st.rerun()
    
    # Tab 2: Aggiungi BU
    with tab2:
        st.subheader("Gestione Business Units")
        with st.form("add_bu_form"):
            new_bu_name = st.text_input("Nome BU")
            if st.form_submit_button("➕ Aggiungi BU"):
                if new_bu_name:
                    add_bu(new_bu_name)
                    st.success(f"✅ BU '{new_bu_name}' aggiunta!")
                    st.rerun()
        
        st.write("**BU Esistenti:**")
        for bu in st.session_state.business_units:
            st.write(f"• {bu}")
    
    # Tab 3: Aggiungi Task
    with tab3:
        st.subheader("Gestione Task")
        with st.form("add_task_form"):
            task_name = st.text_input("Nome Task")
            task_bu = st.selectbox("BU Associata", st.session_state.business_units)
            if st.form_submit_button("➕ Aggiungi Task"):
                if task_name:
                    add_task(task_name, task_bu)
                    st.success(f"✅ Task '{task_name}' aggiunto!")
                    st.rerun()
    
    st.divider()
    
    # Export/Import
    st.subheader("💾 Backup Dati")
    
    if st.button("📥 Esporta Configurazione"):
        data = {
            "employees": st.session_state.employees,
            "business_units": st.session_state.business_units,
            "tasks": st.session_state.tasks,
            "timestamp": datetime.now().isoformat()
        }
        st.download_button(
            label="⬇️ Download JSON",
            data=json.dumps(data, indent=2),
            file_name=f"team_config_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )

# Main content
# Metrics row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👥 Risorse Totali", len(st.session_state.employees))

with col2:
    st.metric("🏢 Business Units", len(st.session_state.business_units))

with col3:
    st.metric("📋 Task Attivi", len([t for t in st.session_state.tasks if t["status"] == "Active"]))

with col4:
    temp_resources = len([e for e in st.session_state.employees if "(Temp)" in e["role"]])
    st.metric("⏱️ Risorse Temporanee", temp_resources)

st.divider()

# Main view tabs
main_tab1, main_tab2, main_tab3, main_tab4 = st.tabs([
    "🏢 Vista per BU", 
    "👥 Gestione Allocazioni", 
    "📊 Analytics", 
    "📋 Task Management"
])

# TAB 1: Vista per BU
with main_tab1:
    st.header("Organizzazione per Business Unit")
    
    for bu in st.session_state.business_units:
        with st.expander(f"📁 {bu}", expanded=True):
            bu_employees = [e for e in st.session_state.employees if bu in e["allocation"]]
            bu_tasks = [t for t in st.session_state.tasks if t["bu"] == bu and t["status"] == "Active"]
            
            col_left, col_right = st.columns([2, 1])
            
            with col_left:
                st.subheader("👥 Risorse")
                if bu_employees:
                    for emp in bu_employees:
                        allocation_pct = emp["allocation"].get(bu, 0)
                        cols = st.columns([3, 1, 1])
                        
                        with cols[0]:
                            st.write(f"**{emp['name']}** - {emp['role']}")
                        with cols[1]:
                            st.progress(allocation_pct / 100)
                            st.caption(f"{allocation_pct}%")
                        with cols[2]:
                            if st.button("✏️", key=f"edit_{emp['id']}_{bu}"):
                                st.session_state[f"editing_{emp['id']}"] = True
                else:
                    st.info("Nessuna risorsa allocata a questa BU")
            
            with col_right:
                st.subheader("📋 Task")
                if bu_tasks:
                    for task in bu_tasks:
                        st.write(f"✓ {task['name']}")
                else:
                    st.info("Nessun task attivo")

# TAB 2: Gestione Allocazioni
with main_tab2:
    st.header("Gestione Allocazioni Risorse")
    
    selected_employee = st.selectbox(
        "Seleziona Risorsa",
        options=st.session_state.employees,
        format_func=lambda x: f"{x['name']} - {x['role']}"
    )
    
    if selected_employee:
        st.subheader(f"Allocazione per {selected_employee['name']}")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.write("**Distribuzione Corrente:**")
            current_allocation = selected_employee["allocation"]
            
            # Create allocation inputs
            new_allocation = {}
            remaining = 100
            
            st.write("**Modifica Allocazione:**")
            
            # Show all BUs
            for bu in st.session_state.business_units:
                current_value = current_allocation.get(bu, 0)
                value = st.slider(
                    f"{bu}",
                    min_value=0,
                    max_value=100,
                    value=int(current_value),
                    step=5,
                    key=f"alloc_{selected_employee['id']}_{bu}"
                )
                if value > 0:
                    new_allocation[bu] = value
            
            total = sum(new_allocation.values())
            
            if total != 100:
                st.warning(f"⚠️ Totale allocazione: {total}% (deve essere 100%)")
            else:
                st.success(f"✅ Allocazione totale: {total}%")
            
            col_btn1, col_btn2 = st.columns(2)
            with col_btn1:
                if st.button("💾 Salva Allocazione", type="primary", disabled=(total != 100)):
                    update_allocation(selected_employee["id"], new_allocation)
                    st.success("✅ Allocazione aggiornata!")
                    st.rerun()
            
            with col_btn2:
                if st.button("🗑️ Rimuovi Risorsa", type="secondary"):
                    if st.session_state.get(f"confirm_delete_{selected_employee['id']}", False):
                        remove_employee(selected_employee["id"])
                        st.success("✅ Risorsa rimossa!")
                        st.rerun()
                    else:
                        st.session_state[f"confirm_delete_{selected_employee['id']}"] = True
                        st.warning("⚠️ Clicca di nuovo per confermare la rimozione")
        
        with col2:
            # Visualization
            if new_allocation:
                fig = go.Figure(data=[go.Pie(
                    labels=list(new_allocation.keys()),
                    values=list(new_allocation.values()),
                    hole=0.4,
                    marker=dict(colors=px.colors.qualitative.Set3)
                )])
                fig.update_layout(
                    title="Distribuzione Allocazione",
                    height=300,
                    showlegend=True
                )
                st.plotly_chart(fig, use_container_width=True)

# TAB 3: Analytics
with main_tab3:
    st.header("📊 Analytics & Insights")
    
    # BU Resource Distribution
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Distribuzione Risorse per BU")
        
        bu_counts = {}
        for bu in st.session_state.business_units:
            # Count FTE (Full Time Equivalent)
            fte = sum(emp["allocation"].get(bu, 0) / 100 for emp in st.session_state.employees)
            bu_counts[bu] = round(fte, 2)
        
        fig = go.Figure(data=[go.Bar(
            x=list(bu_counts.keys()),
            y=list(bu_counts.values()),
            marker_color='lightblue',
            text=list(bu_counts.values()),
            textposition='auto',
        )])
        fig.update_layout(
            title="FTE per Business Unit",
            xaxis_title="Business Unit",
            yaxis_title="Full Time Equivalent (FTE)",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Composizione Team per Ruolo")
        
        role_counts = {}
        for emp in st.session_state.employees:
            role = emp["role"].replace(" (Temp)", "")
            role_counts[role] = role_counts.get(role, 0) + 1
        
        fig = go.Figure(data=[go.Pie(
            labels=list(role_counts.keys()),
            values=list(role_counts.values()),
            hole=0.3
        )])
        fig.update_layout(
            title="Distribuzione per Ruolo",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Detailed allocation table
    st.subheader("📋 Tabella Dettagliata Allocazioni")
    
    table_data = []
    for emp in st.session_state.employees:
        for bu, pct in emp["allocation"].items():
            table_data.append({
                "Nome": emp["name"],
                "Ruolo": emp["role"],
                "Business Unit": bu,
                "Allocazione %": pct,
                "FTE": round(pct / 100, 2)
            })
    
    df = pd.DataFrame(table_data)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Download button
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Scarica Report CSV",
        data=csv,
        file_name=f"team_allocation_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv"
    )

# TAB 4: Task Management
with main_tab4:
    st.header("📋 Gestione Task")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Task Attivi")
        
        for task in st.session_state.tasks:
            if task["status"] == "Active":
                with st.container():
                    cols = st.columns([3, 2, 1])
                    
                    with cols[0]:
                        st.write(f"**{task['name']}**")
                    
                    with cols[1]:
                        st.caption(f"BU: {task['bu']}")
                    
                    with cols[2]:
                        if st.button("🗑️", key=f"del_task_{task['id']}"):
                            remove_task(task['id'])
                            st.rerun()
                    
                    st.divider()
    
    with col2:
        st.subheader("Task per BU")
        
        task_by_bu = {}
        for task in st.session_state.tasks:
            if task["status"] == "Active":
                bu = task["bu"]
                task_by_bu[bu] = task_by_bu.get(bu, 0) + 1
        
        for bu, count in task_by_bu.items():
            st.metric(bu, count)

# Footer
st.divider()
st.caption(f"Dashboard aggiornata: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
