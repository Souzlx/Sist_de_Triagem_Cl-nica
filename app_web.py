import streamlit as st
import requests
import time
from typing import Dict, List

# Configuração da página
st.set_page_config(
    page_title="Sistema de Triagem Clínica", 
    page_icon="📋", 
    layout="centered"
)

# Estilização CSS
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        border-radius: 4px;
        height: 3em;
        background-color: #2c3e50;
        color: white;
        font-weight: bold;
    }
    div[data-baseweb="select"] {
        border: 1px solid #bdc3c7;
        border-radius: 4px;
    }
    </style>
    """, unsafe_allow_html=True)

# Definição do catálogo de sintomas
CATALOGO_SINTOMAS: Dict[str, str] = {
    "Febre": "febre", "Tosse": "tosse", "Dor de garganta": "dor_de_garganta",
    "Fadiga": "fadiga", "Dor de cabeça": "dor_de_cabeca", "Falta de ar": "falta_de_ar",
    "Dor no peito": "dor_no_peito", "Náusea": "nausea", "Vômito": "vomito",
    "Dor abdominal": "dor_abdominal", "Dor no estômago": "dor_no_estomago",
    "Pressão no rosto": "pressao_no_rosto", "Coriza": "coriza", "Espirros": "espirros",
    "Perda de peso": "perda_de_peso_inexplicavel", "Dores no corpo": "dores_no_corpo",
    "Produção de muco": "producao_de_muco", "Dificuldade para engolir": "dificuldade_engolir",
    "Necessidade frequente de urinar": "necessidade_frequente_urinar", "Chiado ao respirar": "chiado_ao_respirar",
    "Inchaço nas amígdalas": "inchaco_amigdalas", "Falta de apetite": "perda_de_apetite",
    "Sensibilidade à luz/som": "sensibilidade_luz_som", "Dor ao urinar": "dor_ao_urinar",
    "Diarreia": "diarreia", "Perda de paladar/olfato": "perda_paladar_olfato",
    "Visão embaçada": "visao_embacada", "Tontura": "tontura"
}

def renderizar_interface() -> None:
    """Renderiza os componentes da interface clínica."""
    st.title("Sistema de Triagem Clínica")
    st.subheader("Análise de Sintomas")
    st.divider()

    st.markdown("### Seleção de Sintomas do Paciente")
    sintomas_selecionados_nomes = st.multiselect(
        "Selecione os sintomas descritos:",
        options=list(CATALOGO_SINTOMAS.keys()),
        placeholder="Clique para buscar..."
    )

    if st.button("Processar Diagnóstico"):
        if not sintomas_selecionados_nomes:
            st.warning("Selecione pelo menos um sintoma para prosseguir com a análise.")
        else:
            processar_analise(sintomas_selecionados_nomes)

def processar_analise(nomes: List[str]) -> None:
    """Envia os sintomas selecionados para a API e exibe os resultados."""
    chaves_prolog = [CATALOGO_SINTOMAS[nome] for nome in nomes]
    
    with st.status("Processando análise clínica...", expanded=True) as status:
        time.sleep(0.5)
        try:
            response = requests.post("http://127.0.0.1:5000/diagnosticar", json={"sintomas": chaves_prolog})
            response.raise_for_status()
            resultado = response.json().get("diagnostico")
            
            if isinstance(resultado, list):
                st.write("Diagnósticos possíveis identificados:")
                for diag in resultado:
                    st.markdown(f"- **{diag.replace('_', ' ').upper()}**")
            else:
                st.write(f"Resultado da análise: {resultado}")
            
            status.update(label="Análise concluída.", state="complete", expanded=False)
        except requests.exceptions.RequestException as e:
            st.error(f"Erro de conexão com o servidor de inferência: {e}")
            status.update(label="Erro no processamento.", state="error")

# Execução do fluxo
if __name__ == "__main__":
    renderizar_interface()

    # Sidebar
    st.sidebar.markdown("---")
    st.sidebar.info("Atenção: Esta ferramenta de suporte à decisão clínica não substitui o julgamento médico profissional.")