
# Changelog

- Se agregaron los archivos iniciales.
- Se agregó `ResultadoEnergetico` para manipular mas eficientemente el resultado de la calculadora ESA.
- Se agregó la clase `AhorroEnergetico` para simpleficar el cálculo de ahorro.
- Se creo la super clase `Panel` para poder crear variantes de paneles solares con sus características.
    - `PanelMonocristalino`
    - `PanelPolicristalino`
    - `PanelCdTE`
    - `PanelPerovskita`
    - `PanelOPV`
- Se agregaron dos `enum` los cuales contienen las `Provincias` y los `Meses` para estandarizacion.
- Se agrego la clase `Territorio`, la cual nos permitira poder parsear la informacion del archivo `data2.csv` usando el enum de `Provincias` y `Meses`, los cuales pertenecen a la NASA y son de covertura nacional.
- Se movieron `ResultadoEnergetico` y `calculadora_esa` a `paneles.py`.
- Se renombró `ResultadoEnergetico` a `Paneles_ResultadoEnergetico` en `paneles.py` y el notebook ahora la importa (junto con `calculadora_esa`) en vez de redefinirla. Notebook corregido: import de `shapely` sin `%pip`, sin `input()`, distancias en grados→km (~111 km/grado), latitud de Paraná corregida (-31.73), se quitó la calculadora vieja con `input()`, `AhorroEnergetico` recibe panel, horas de sol pico y cantidad de paneles (consumo y costo escalados por días, ahorro nunca negativo), y las horas de sol pico salen de `valor_en(...)` en vez de 5.5 fijo.
- Unificación con la versión de GitHub: se mantiene la clase `Calcular` y el registro `Paneles` del compañero, se completó `Calcular.por_consumo(consumo_kwh)` (paneles necesarios para cubrir el consumo del período, 0 si el consumo es ≤ 0) y se eliminó la clase duplicada `Calculadora` de `paneles.py`; `AhorroEnergetico` ahora usa `Calcular`.
