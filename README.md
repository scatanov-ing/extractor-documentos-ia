# extractor-documentos-ia

Extracción inteligente de datos de documentos de contratación pública colombiana usando IA (Claude) y BigQuery.
El proyecto descarga contratos del SECOP II, extrae información estructurada con un modelo de lenguaje y la carga en un almacén de datos para su análisis.

## Fuente de datos

- **Conjunto:** [SECOP II – Contratos Electrónicos](https://www.datos.gov.co/Gastos-Gubernamentales/SECOP-II-Contratos-Electr-nicos/jbjy-vk9h) (identificador `jbjy-vk9h`).
- **Portal:** [datos.gov.co](https://www.datos.gov.co), portal de datos abiertos del Gobierno de Colombia.
- **Licencia:** datos abiertos publicados por Colombia Compra Eficiente; pueden usarse y redistribuirse citando la fuente.

## Requisitos

- Python 3.12 o superior.
- Conexión a internet para consultar la API de datos.gov.co.
- (Opcional) Un App Token de Socrata para evitar límites de velocidad de la API.

Las dependencias de Python están en `requirements.txt`.

## Instalación

1. Clona el repositorio y entra en la carpeta:

   ```bash
   git clone <url-del-repositorio>
   cd extractor-documentos-ia
   ```

2. Crea el entorno virtual:

   ```bash
   python -m venv .venv
   ```

3. Activa el entorno virtual:

   - Windows (PowerShell): `.venv\Scripts\Activate.ps1`
   - Linux / macOS: `source .venv/bin/activate`

4. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

5. (Opcional) Define el App Token como variable de entorno; nunca lo escribas en el código:

   - Windows (PowerShell): `$env:SOCRATA_APP_TOKEN = "tu_token"`
   - Linux / macOS: `export SOCRATA_APP_TOKEN="tu_token"`

## Uso

Con el entorno virtual activo, ejecuta:

```bash
python secop_descarga.py
```

El script descarga 100 contratos y los guarda en `data/contratos_secop.csv`. Al terminar muestra cuántos registros y columnas se guardaron. La carpeta `data/` está excluida de Git.

## Hoja de ruta

- [ ] **Semana 1:** descarga de datos del SECOP II.
- [ ] **Semana 2:** extracción de información con Gemini.
- [ ] **Semana 3:** carga de los datos a BigQuery.
- [ ] **Semana 4:** evaluación de resultados y release v1.0.

## Licencia

El código se distribuye bajo la licencia MIT. Consulta el archivo [LICENSE](LICENSE).
