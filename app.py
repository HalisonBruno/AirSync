import streamlit as st
import requests
import json

st.set_page_config(page_title="Integrador IA", layout="centered")

st.title("🔄 Integrador: Airtable ➔ IA ➔ Telegram")
st.write("Busque um item via REST, processe com Inteligência Artificial e dispare a notificação.")

# --- BARRA LATERAL: CREDENCIAIS ---
st.sidebar.header("🔑 Credenciais (REST APIs)")
st.sidebar.markdown("Preencha para habilitar a integração.")

with st.sidebar.form("credentials_form"):
    airtable_token = st.text_input("Airtable Token (PAT)", type="password")
    airtable_base = st.text_input("Airtable Base ID")
    airtable_table = st.text_input("Airtable Table Name", value="Tabela 1")
    
    gemini_key = st.text_input("Gemini API Key", type="password")
    
    telegram_token = st.text_input("Telegram Bot Token", type="password")
    telegram_chat = st.text_input("Telegram Chat ID")
    
    submit_credentials = st.form_submit_button("Salvar Credenciais")

# --- FUNÇÕES DE INTEGRAÇÃO REST ---

def get_latest_airtable_record():
    """Busca o último registro no Airtable via REST API"""
    url = f"https://api.airtable.com/v0/{airtable_base}/{airtable_table}?maxRecords=1&sort[0][field]=Created&sort[0][direction]=desc"
    headers = {
        "Authorization": f"Bearer {airtable_token}",
        "Content-Type": "application/json"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    records = response.json().get('records', [])
    if not records:
        return None
    return records[0]['fields']

def generate_summary(text_data):
    """Gera o resumo usando a REST API do Gemini"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={gemini_key}"
    headers = {"Content-Type": "application/json"}
    
    prompt = f"Por favor, analise os seguintes dados e crie uma descrição curta e profissional para enviar à equipe:\n\n{json.dumps(text_data, ensure_ascii=False)}"
    
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    data = response.json()
    return data['candidates'][0]['content']['parts'][0]['text']

def send_telegram_message(message):
    """Envia a mensagem via REST API do Telegram"""
    url = f"https://api.telegram.org/bot{telegram_token}/sendMessage"
    payload = {
        "chat_id": telegram_chat,
        "text": message,
        "parse_mode": "Markdown"
    }
    response = requests.post(url, json=payload)
    response.raise_for_status()
    return response.json()

# --- INTERFACE PRINCIPAL ---

if st.button("🚀 Iniciar Fluxo de Integração", type="primary"):
    if not (airtable_token and airtable_base and gemini_key and telegram_token and telegram_chat):
        st.warning("⚠️ Preencha todas as credenciais na barra lateral primeiro.")
    else:
        try:
            with st.spinner("Buscando dados no Airtable..."):
                record = get_latest_airtable_record()
            
            if record:
                st.success("✅ Dados encontrados no Airtable!")
                st.json(record)
                
                with st.spinner("Gerando descrição com IA..."):
                    ai_summary = generate_summary(record)
                
                st.success("✅ Resumo gerado!")
                st.info(ai_summary)
                
                with st.spinner("Enviando para o Telegram..."):
                    send_telegram_message(ai_summary)
                
                st.success("✅ Mensagem disparada com sucesso no Telegram!")
            else:
                st.info("A tabela do Airtable está vazia.")
                
        except requests.exceptions.HTTPError as e:
            st.error(f"Erro na requisição REST: {e.response.text}")
        except Exception as e:
            st.error(f"Ocorreu um erro inesperado: {str(e)}")