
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