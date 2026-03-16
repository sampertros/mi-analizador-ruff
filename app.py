import streamlit as st
import subprocess
import tempfile
import os

st.set_page_config(page_title="Ruff Code Review", page_icon="🐍")

st.title("🐍 Analizador de Código Python")
st.markdown("Pega tu código abajo para revisarlo con **Ruff**.")

code_input = st.text_area("Editor de código:", height=300, placeholder="def mi_funcion():\n    pass")

if st.button("Analizar ahora"):
    if code_input:
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
            f.write(code_input)
            path = f.name
        
        try:
            # Ejecutamos ruff check
            result = subprocess.run(["ruff", "check", path], capture_output=True, text=True)
            output = result.stdout or result.stderr
            
            if not output.strip():
                st.success("✨ ¡Excelente! No se encontraron errores de estilo ni bugs.")
            else:
                st.error("Se encontraron los siguientes detalles:")
                st.code(output.replace(path, "codigo_usuario.py"), language="text")
        finally:
            os.unlink(path)
    else:
        st.warning("Escribe algo de código primero.")
