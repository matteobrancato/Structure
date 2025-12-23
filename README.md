# 🎯 Team Resource Management Dashboard

Dashboard interattiva professionale per la gestione delle risorse del team di automazione, costruita con Streamlit.

## 🚀 Caratteristiche Principali

### ✨ Funzionalità
- **Gestione Risorse Dinamica**: Aggiungi, modifica e rimuovi membri del team
- **Allocazione Flessibile**: Dividi le risorse su più BU con percentuali personalizzabili
- **Risorse Temporanee**: Distingui tra risorse permanenti e temporanee
- **Gestione BU**: Crea e gestisci Business Units personalizzate
- **Task Management**: Associa e gestisci task per ogni BU
- **Analytics Avanzate**: Visualizzazioni grafiche e report dettagliati
- **Export/Import**: Backup e ripristino della configurazione

### 📊 Sezioni Dashboard

1. **Vista per BU**: Visualizzazione organizzativa delle risorse per Business Unit
2. **Gestione Allocazioni**: Interfaccia per modificare la distribuzione delle risorse
3. **Analytics**: Grafici e metriche per analisi approfondite
4. **Task Management**: Gestione completa dei task associati alle BU

## 🛠️ Installazione

### Prerequisiti
- Python 3.8 o superiore
- pip (package manager Python)

### Setup

1. **Installa le dipendenze:**
```bash
pip install streamlit pandas plotly python-pptx
```

2. **Avvia la dashboard:**
```bash
streamlit run team_dashboard.py
```

3. **Apri il browser:**
La dashboard si aprirà automaticamente su `http://localhost:8501`

## 📖 Guida all'Uso

### 1️⃣ Aggiungere una Risorsa

1. Vai nella **sidebar** → Tab "👥 Persone"
2. Compila i campi:
   - **Nome**: Nome completo della risorsa
   - **Ruolo**: Seleziona il ruolo (Lead, Key AQA, Developer, etc.)
   - **Business Unit**: Seleziona la BU di assegnazione iniziale
   - **Risorsa Temporanea**: Spunta se la risorsa è temporanea
3. Clicca **"➕ Aggiungi Risorsa"**

### 2️⃣ Modificare l'Allocazione

1. Vai nel tab **"👥 Gestione Allocazioni"**
2. Seleziona la risorsa dal menu a tendina
3. Usa gli **slider** per distribuire la percentuale tra le BU:
   - Ogni slider va da 0% a 100%
   - Il totale deve essere esattamente 100%
4. Visualizza il grafico a torta in tempo reale
5. Clicca **"💾 Salva Allocazione"** quando il totale è 100%

**Esempio di Split:**
- Leadership: 30%
- QA Team: 50%
- Development: 20%
- **Totale: 100%** ✅

### 3️⃣ Aggiungere una Business Unit

1. Sidebar → Tab "🏢 BU"
2. Inserisci il nome della nuova BU
3. Clicca **"➕ Aggiungi BU"**
4. La BU sarà disponibile immediatamente per le allocazioni

### 4️⃣ Gestire i Task

1. Sidebar → Tab "📋 Task"
2. Inserisci:
   - **Nome Task**: Descrizione del task
   - **BU Associata**: Seleziona la BU responsabile
3. Clicca **"➕ Aggiungi Task"**

**Rimuovere un task:**
- Vai nel tab principale **"📋 Task Management"**
- Clicca sul pulsante 🗑️ accanto al task da rimuovere

### 5️⃣ Visualizzare Analytics

Nel tab **"📊 Analytics"** troverai:

- **FTE per BU**: Grafico a barre con Full Time Equivalent
- **Composizione Team**: Grafico a torta per ruolo
- **Tabella Dettagliata**: Vista completa di tutte le allocazioni
- **Export CSV**: Scarica un report completo

### 6️⃣ Backup e Ripristino

**Esportare la configurazione:**
1. Sidebar → "💾 Backup Dati"
2. Clicca **"📥 Esporta Configurazione"**
3. Scarica il file JSON con timestamp

Il file JSON contiene:
- Elenco completo delle risorse
- Business Units configurate
- Task attivi
- Timestamp dell'export

## 🎨 Interfaccia

### Metriche in Evidenza (Top Dashboard)
- 👥 **Risorse Totali**: Numero totale di membri del team
- 🏢 **Business Units**: Numero di BU configurate
- 📋 **Task Attivi**: Task in stato "Active"
- ⏱️ **Risorse Temporanee**: Conteggio risorse temporanee

### Vista per BU
Ogni BU mostra:
- **Risorse allocate** con percentuale e barra di progresso
- **Task associati** alla BU
- **Pulsante di modifica** rapida per ogni risorsa

### Gestione Allocazioni
- **Slider interattivi** per ogni BU (step 5%)
- **Validazione in tempo reale** del totale
- **Visualizzazione grafica** (grafico a torta)
- **Conferma salvataggio** solo quando totale = 100%

## 💡 Suggerimenti e Best Practices

### Allocazione Risorse
- ✅ Distribuisci sempre al 100%
- ✅ Usa incrementi del 5% per precisione
- ✅ Considera la capacità effettiva della risorsa
- ⚠️ Risorse temporanee vanno marcate come tali

### Organizzazione BU
- 📁 Crea BU specifiche per progetto o funzione
- 📁 Mantieni nomi BU chiari e consistenti
- 📁 Raggruppa task correlati nella stessa BU

### Task Management
- 📋 Associa task alla BU principale responsabile
- 📋 Usa nomi task descrittivi e specifici
- 📋 Rimuovi task completati per mantenere la dashboard pulita

### Analytics e Reporting
- 📊 Usa la tabella dettagliata per analisi approfondite
- 📊 Esporta CSV regolarmente per tracking storico
- 📊 Monitora FTE per bilanciare il carico di lavoro

## 🔧 Personalizzazione

### Aggiungere Nuovi Ruoli
Modifica la lista nel form "Aggiungi Risorsa":
```python
new_role = st.selectbox("Ruolo", [
    "Lead", 
    "Key AQA", 
    "AQA", 
    "Developer", 
    "Manager", 
    "Analyst",
    "IL_TUO_NUOVO_RUOLO"  # Aggiungi qui
])
```

### Modificare Colori e Stile
Il CSS personalizzato si trova all'inizio del file `team_dashboard.py`:
```python
st.markdown("""
<style>
    .main-header {
        color: #1f77b4;  /* Modifica il colore */
    }
    /* Altri stili... */
</style>
""", unsafe_allow_html=True)
```

## 📊 Struttura Dati

### Employee Object
```json
{
    "id": 1,
    "name": "Nome Cognome",
    "role": "Key AQA",
    "bu": "QA Team",
    "allocation": {
        "QA Team": 70,
        "Development": 30
    }
}
```

### Task Object
```json
{
    "id": 1,
    "name": "Test Automation",
    "bu": "QA Team",
    "status": "Active"
}
```

## 🐛 Troubleshooting

### La dashboard non si avvia
```bash
# Reinstalla le dipendenze
pip install --upgrade streamlit pandas plotly python-pptx
```

### Errore "port already in use"
```bash
# Usa una porta diversa
streamlit run team_dashboard.py --server.port 8502
```

### Perdita dati dopo riavvio
- La dashboard usa `session_state` temporaneo
- Usa la funzione **"📥 Esporta Configurazione"** per backup
- Per persistenza permanente, considera l'integrazione con database

## 🚀 Prossimi Sviluppi Suggeriti

- 💾 Database persistente (SQLite/PostgreSQL)
- 📅 Timeline e pianificazione temporale
- 👤 Sistema di autenticazione utenti
- 📧 Notifiche email per cambio allocazioni
- 📱 Export report PDF
- 🔄 Import da file Excel/CSV
- 🎯 Dashboard KPI e obiettivi
- 📊 Grafici Gantt per task

## 📞 Supporto

Per domande o problemi:
1. Controlla la sezione Troubleshooting
2. Verifica la documentazione Streamlit: https://docs.streamlit.io
3. Controlla i log nella console

## 📄 Licenza

Questo progetto è sviluppato per uso interno del team di automazione.

---

**Versione**: 1.0.0  
**Ultimo Aggiornamento**: Dicembre 2024  
**Sviluppato con**: Streamlit, Plotly, Pandas
