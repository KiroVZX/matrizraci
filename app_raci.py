import pandas as pd
import streamlit as st
import io

# 1. Configuración de la página para que use todo el ancho
st.set_page_config(page_title="Matriz RACI Interactiva", layout="wide")

st.title("📊 Matriz RACI Interactiva y Dinámica")
st.markdown("Haz doble clic en cualquier celda para **cambiar el rol** desde un menú desplegable.")

# 2. Datos iniciales (Solo la propuesta con el CGO)
if "raci_data" not in st.session_state:
    st.session_state.raci_data = pd.DataFrame({
        "Actividades Críticas del Proceso": [
            "1. Emisión y Entrega de Solicitudes de Costos",
            "2. Recepción y Filtro de Control de Calidad",
            "3. Asignación y Distribución de Casos",
            "4. Ejecución del Estimado Presupuestario (ESTIMANET)",
            "5. Revisión y Validación Técnica del Informe",
            "6. Cierre del Caso y Emisión de Informe GEO"
        ],
        "Gerente / Superintendente": ["I", "I", "I", "I", "I", "A"],
        "Analista Mayor (PP & CG)": ["I", "R/A", "I", "I", "C", "I"],
        "Analista de Control de Gestión Operativa (CGO)": ["I", "R", "R", "I", "I", "C"],
        "Supervisor (Implantación / Definición)": ["I", "C", "R/A", "A", "R/A", "R"],
        "Analistas de Costos (Implantación / Definición)": ["I", "I", "I", "R", "I", "I"],
        "Unidades Usuarias requirientes": ["R", "I", "I", "C", "I", "I"]
    })

# 3. Configurar las columnas para que sean menús desplegables interactivos
opciones_rol = ["R", "A", "C", "I", "R/A", ""]
column_config = {
    "Actividades Críticas del Proceso": st.column_config.TextColumn("Actividades Críticas del Proceso", disabled=True) # Bloqueamos esta columna para que no se edite el nombre de la tarea
}

# Aplicamos el menú desplegable a todas las columnas de cargos
for col in st.session_state.raci_data.columns[1:]:
    column_config[col] = st.column_config.SelectboxColumn(
        col,
        help=f"Asigna el rol para {col}",
        width="medium",
        options=opciones_rol
    )

# 4. Mostrar la tabla interactiva
df_editado = st.data_editor(
    st.session_state.raci_data,
    column_config=column_config,
    hide_index=True,
    use_container_width=True,
    height=250
)

# 5. Leyenda Visual (Con colores tipo Excel)
st.markdown("### 🏷️ Leyenda de Roles")
col1, col2, col3, col4, col5 = st.columns(5)
with col1: st.success("**R (Responsable):** Ejecuta la tarea directamente.")
with col2: st.error("**A (Aprobador):** Rinde cuentas y valida el trabajo.")
with col3: st.warning("**C (Consultado):** Expertos a quienes se pide opinión.")
with col4: st.info("**I (Informado):** Deben conocer el estatus.")
with col5: st.info("🔵 **R/A:** Ejecuta y rinde cuentas.")

# 6. Botón para exportar los datos modificados a Excel
st.markdown("---")
st.subheader("📥 Exportar Matriz")

# Crear el archivo Excel en la memoria
buffer = io.BytesIO()
with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
    df_editado.to_excel(writer, index=False, sheet_name='Matriz_Interactiva')

st.download_button(
    label="Descargar Matriz Modificada en Excel",
    data=buffer.getvalue(),
    file_name="Matriz_RACI_Actualizada.xlsx",
    mime="application/vnd.ms-excel"
)