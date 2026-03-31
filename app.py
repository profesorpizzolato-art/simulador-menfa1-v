# core_estado.py

class Estado:
    def __init__(self):
        self.presion = 0
        self.caudal = 0
        self.profundidad = 0
        self.evento = "normal"
        self.historial = []
      def ciclo_simulacion(estado):
    estado = calcular_motor(estado)
    estado = simular_bombas(estado)
    estado = torque_drag(estado)
    return estado
import random

def evento_pozo(estado):
    eventos = ["kick", "perdida", "gas", "normal"]
    estado.evento = random.choice(eventos)
    return estado
def alarmas(estado):
    if estado.presion > 4500:
        return "ALERTA: POSIBLE KICK"
      if estado.evento == "kick":
    st.warning("Evento detectado")

    respuesta = st.selectbox("Acción", ["cerrar BOP", "seguir bombeando"])

    if respuesta == "cerrar BOP":
        st.success("Correcto")
    else:
        st.error("Incorrecto")
      
