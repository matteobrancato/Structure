#!/bin/bash

# Team Resource Dashboard - Quick Start Script

echo "🎯 Team Resource Management Dashboard"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 non trovato. Installa Python 3.8 o superiore."
    exit 1
fi

echo "✅ Python 3 trovato: $(python3 --version)"
echo ""

# Check if pip is installed
if ! command -v pip &> /dev/null && ! command -v pip3 &> /dev/null; then
    echo "❌ pip non trovato. Installa pip."
    exit 1
fi

echo "✅ pip trovato"
echo ""

# Check if requirements are installed
echo "📦 Verifica dipendenze..."
if ! python3 -c "import streamlit" &> /dev/null; then
    echo "⚠️  Dipendenze mancanti. Installazione in corso..."
    echo ""
    
    if command -v pip3 &> /dev/null; then
        pip3 install -r requirements.txt
    else
        pip install -r requirements.txt
    fi
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ Dipendenze installate con successo!"
    else
        echo ""
        echo "❌ Errore durante l'installazione delle dipendenze."
        exit 1
    fi
else
    echo "✅ Dipendenze già installate"
fi

echo ""
echo "🚀 Avvio dashboard..."
echo ""
echo "La dashboard si aprirà automaticamente nel browser."
echo "URL: http://localhost:8501"
echo ""
echo "Per fermare la dashboard, premi CTRL+C"
echo ""
echo "======================================"
echo ""

# Run Streamlit
streamlit run team_dashboard.py
