import streamlit as st
import os
import subprocess

# Configuración básica de la página
st.set_page_config(page_title="Vinted Bot Dashboard", page_icon="🛍️")
st.title("🤖 Panel de Control - Vinted Bot")

# Función para saber si el bot está trabajando o no
def is_bot_running():
    try:
        # Busca si hay algún proceso llamado bot.py
        output = subprocess.check_output("pgrep -f bot.py", shell=True)
        return True if output else False
    except subprocess.CalledProcessError:
        return False

estado = is_bot_running()

# --- SECCIÓN 1: EL INTERRUPTOR ---
st.subheader("⚙️ Estado del Motor")
if estado:
    st.success("🟢 El bot está ENCENDIDO y buscando chollos en segundo plano.")
    if st.button("🛑 Apagar Bot", type="primary"):
        os.system("pkill -f bot.py")
        st.rerun() # Recarga la web
else:
    st.error("🔴 El bot está APAGADO.")
    if st.button("🚀 Encender Bot", type="primary"):
        # Lo arranca igual que hacías tú a mano
        os.system("nohup python3 bot.py > nohup.out 2>&1 &")
        st.rerun()

st.divider()

# --- SECCIÓN 2: EL VISOR DE LOGS ---
st.subheader("📝 Últimos movimientos (Logs)")
if os.path.exists("nohup.out"):
    with open("nohup.out", "r") as f:
        lineas = f.readlines()
        # Mostramos solo las últimas 20 líneas para no saturar la web
        log_text = "".join(lineas[-20:])
        st.code(log_text, language="bash")
        
    if st.button("🔄 Actualizar Logs"):
        st.rerun()
else:
    st.info("Aún no hay registros. Enciende el bot para empezar.")
