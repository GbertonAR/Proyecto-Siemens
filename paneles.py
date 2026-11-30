import math

class Panel:
    
    """
    Clase para definir los diferente tipos de paneles solares
    """
    
    def __init__(self, eficiencia: int, potencia_pico: int, produccion_x_m2: float, factor_perdida: float = 0.80,):
        self.eficiencia = eficiencia 
        """Porcentaje de eficiencia"""
        self.potencia_pico = potencia_pico
        """Potencia pico en W"""
        self.produccion_x_m2 = produccion_x_m2
        """Produccion por M2 por dia | kWh * M2 * dia"""
        self.factor_perdida = factor_perdida
        """Rendimiento real (Se suele perder energia por calor y cables)"""

    def produccion_por_area(self, area_m2: float, dias: int):
        """
        Calcula la energia generada en base a los M2
        """
        return self.produccion_x_m2 * area_m2 * dias

    def produccion_por_unidad_instalada(self, cantidad: int, horas_sol_pico: float) -> float:
        """
        Calcula los kWh diarios generados por N paneles usando su factor de pérdida
        """
        potencia_total_kw = (self.potencia_pico * cantidad) / 1000
        return potencia_total_kw * horas_sol_pico * self.factor_perdida

    def paneles_necesarios(self, consumo_diario_kwh: float, horas_sol_pico: float) -> int:
        """
        Da la cantidad mínima de paneles para cubrir un consumo diario.
        """
        energia_por_panel = self.produccion_por_unidad_instalada(1, horas_sol_pico)
        return math.ceil(consumo_diario_kwh / energia_por_panel) # Usamos `math.ceil` para redondear a su techo superior

class PanelMonocristalino(Panel):
    """
    Estándar comercial para hogares e industria
    """
    def __init__(self, eficiencia = 20, potencia_pico = 200, produccion_x_m2 = 0.75, factor_perdida = 0.8):
        super().__init__(eficiencia, potencia_pico, produccion_x_m2, factor_perdida)

class PanelPolicristalino(Panel):
    """
    Comercial, aunque desplazado por el monocristalino
    """
    def __init__(self, eficiencia = 15, potencia_pico = 150, produccion_x_m2 = 0.55, factor_perdida = 0.77):
        super().__init__(eficiencia, potencia_pico, produccion_x_m2, factor_perdida)

class PanelCdTE(Panel):
    """
    Telururo de Cadmio - Comercial, usado sobre todo en grandes parques solares
    """
    def __init__(self, eficiencia = 18, potencia_pico = 180, produccion_x_m2 = 0.65, factor_perdida = 0.84):
        super().__init__(eficiencia, potencia_pico, produccion_x_m2, factor_perdida)

class PanelPerovskita(Panel):
    """
    Primeros módulos comerciales y fase precomercial
    """
    def __init__(self, eficiencia = 24, potencia_pico = 240, produccion_x_m2 = 0.9, factor_perdida = 0.83):
        super().__init__(eficiencia, potencia_pico, produccion_x_m2, factor_perdida)

class PanelOPV(Panel):
    """
    Células orgánicas - Comercialización de nicho (vidrios, fachadas, interiores)
    """
    def __init__(self, eficiencia = 8, potencia_pico = 80, produccion_x_m2 = 0.3, factor_perdida = 0.82):
        super().__init__(eficiencia, potencia_pico, produccion_x_m2, factor_perdida)

class Paneles_ResultadoEnergetico:
    """
    Clase para manejar mejor el resultado energetico (energia producida en un periodo)
    """
    def __init__(self, energia_kwh: float, dias: int):
        self.energia_kwh = energia_kwh
        self.dias = dias

    def __str__(self):
        return f"La energia producida por el panel es de {self.energia_kwh:.2f} kWh en {self.dias} dias."


def calculadora_esa(horas_pico=5, potencia_w=500, cantidad_dias=1) -> Paneles_ResultadoEnergetico:
    """
    ESA = Energia Solar Automatica (función original del notebook, se mantiene por compatibilidad).
    `horas_pico` es la cantidad de horas de sol a pleno por dia;
    `potencia_w` de un panel solar es generalmente de 500 watts;
    `cantidad_dias` es para calcular la energia de producción segun la cant de dias.
    Ojo: es el cálculo ideal, NO aplica factor de pérdida. Para el cálculo real usar
    `Calcular(horas_pico, dias, panel).por_paneles_instalados(cantidad)` (notebook).
    """
    potencia_kw = potencia_w / 1000  # pasar de W a kW
    energia_kwh = potencia_kw * horas_pico * cantidad_dias
    return Paneles_ResultadoEnergetico(energia_kwh, cantidad_dias)


class Paneles:
    """Tipos de Paneles Solares"""
    MONOCRISTALINO = PanelMonocristalino()
    POLICRISTALINO = PanelPolicristalino()
    CDTE = PanelCdTE()
    PEROVSKITA = PanelPerovskita()
    OPV = PanelOPV()

    lista = [MONOCRISTALINO, POLICRISTALINO, CDTE, PEROVSKITA, OPV]