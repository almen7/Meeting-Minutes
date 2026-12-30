import io
import pandas as pd
from src.schema import MinutaReunion


def generar_excel(minuta: MinutaReunion, df_acciones: pd.DataFrame) -> bytes:
    output = io.BytesIO()

    # Hoja 1: Resumen, Acuerdos y Riesgos
    filas_resumen = [
        {"Sección": "Resumen Ejecutivo", "Detalle": minuta.resumen_ejecutivo}
    ]
    for acuerdo in minuta.acuerdos:
        filas_resumen.append({"Sección": "Acuerdo", "Detalle": acuerdo})
    for riesgo in minuta.riesgos_y_bloqueos:
        filas_resumen.append({"Sección": "Riesgo / Bloqueo", "Detalle": riesgo})

    df_resumen = pd.DataFrame(filas_resumen)

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df_resumen.to_excel(writer, sheet_name="Resumen y Acuerdos", index=False)
        df_acciones.to_excel(writer, sheet_name="Plan de Acción", index=False)

        # Ajusta el ancho de columnas automáticamente para que se lea limpio
        for sheet_name in writer.sheets:
            ws = writer.sheets[sheet_name]
            for col in ws.columns:
                max_len = max(len(str(cell.value or "")) for cell in col)
                ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 60)

    return output.getvalue()


def generar_markdown(minuta: MinutaReunion, df_acciones: pd.DataFrame, fecha_reunion: str) -> str:
    lineas = [
        f"# Minuta de Reunión ({fecha_reunion})",
        "",
        "## Resumen Ejecutivo",
        minuta.resumen_ejecutivo,
        "",
        "## Acuerdos",
    ]
    for acuerdo in minuta.acuerdos:
        lineas.append(f"- {acuerdo}")

    lineas.extend(["", "## Plan de Acción", ""])
    lineas.append("| Tarea | Responsable | Fecha límite | Prioridad |")
    lineas.append("| --- | --- | --- | --- |")
    for _, row in df_acciones.iterrows():
        lineas.append(
            f"| {row['tarea']} | {row['responsable']} | {row['fecha_limite']} | {row['prioridad']} |"
        )

    lineas.extend(["", "## Riesgos y Bloqueos"])
    for riesgo in minuta.riesgos_y_bloqueos:
        lineas.append(f"- {riesgo}")

    return "\n".join(lineas)