"""
CHARGE CORE - Sprint 2 SERS
Prova de Conceito Funcional

Protótipo simulado de gerenciamento inteligente de recarga de veículos elétricos,
com foco em eficiência energética, sustentabilidade e uso de energia renovável.

Funcionalidades:
- Simula geração solar disponível no momento da recarga
- Simula demanda de veículos elétricos conectados
- Distribui potência de forma inteligente
- Calcula economia estimada de CO2
- Gera dados operacionais da prova de conceito
- Exibe dashboard textual no terminal

Autor: Grupo FIAP
"""

from dataclasses import dataclass
from datetime import datetime
import random
import json


@dataclass
class VeiculoEletrico:
    id: int
    usuario: str
    modelo: str
    bateria_atual: float
    bateria_desejada: float
    capacidade_kwh: float
    prioridade: str
    potencia_alocada_kw: float = 0.0
    energia_recebida_kwh: float = 0.0


class ChargeCoreSERS:
    def __init__(self):
        self.potencia_maxima_estacao_kw = 80.0
        self.potencia_rede_kw = 40.0
        self.fator_emissao_rede_kgco2_kwh = 0.45
        self.sessoes = []
        self.historico = []

    def calcular_geracao_solar(self, hora: int) -> float:
        """
        Simula geração fotovoltaica conforme horário.
        A geração é maior entre 10h e 15h e menor no início/fim do dia.
        """
        curva_solar = {
            6: 5, 7: 12, 8: 22, 9: 35, 10: 48, 11: 58,
            12: 62, 13: 60, 14: 52, 15: 40, 16: 25, 17: 12, 18: 4
        }
        return curva_solar.get(hora, 0)

    def adicionar_veiculo(self, usuario, modelo, bateria_atual, bateria_desejada, capacidade_kwh, prioridade):
        veiculo = VeiculoEletrico(
            id=len(self.sessoes) + 1,
            usuario=usuario,
            modelo=modelo,
            bateria_atual=bateria_atual,
            bateria_desejada=bateria_desejada,
            capacidade_kwh=capacidade_kwh,
            prioridade=prioridade
        )
        self.sessoes.append(veiculo)
        print(f"\nVeículo adicionado: {modelo} - Usuário: {usuario}")

    def energia_necessaria(self, veiculo: VeiculoEletrico) -> float:
        diferenca = max(0, veiculo.bateria_desejada - veiculo.bateria_atual)
        return veiculo.capacidade_kwh * (diferenca / 100)

    def distribuir_potencia(self, hora: int):
        solar_kw = self.calcular_geracao_solar(hora)
        potencia_total_disponivel = min(
            self.potencia_maxima_estacao_kw,
            solar_kw + self.potencia_rede_kw
        )

        ativos = [v for v in self.sessoes if self.energia_necessaria(v) > 0]

        if not ativos:
            print("\nNenhuma sessão ativa para carregar.")
            return

        pesos = {"alta": 3, "media": 2, "baixa": 1}
        soma_pesos = sum(pesos.get(v.prioridade, 1) for v in ativos)

        for veiculo in ativos:
            peso = pesos.get(veiculo.prioridade, 1)
            veiculo.potencia_alocada_kw = round((potencia_total_disponivel * peso) / soma_pesos, 2)

    def simular_ciclo_recarga(self, hora: int, duracao_minutos: int):
        self.distribuir_potencia(hora)

        solar_kw = self.calcular_geracao_solar(hora)
        potencia_total = sum(v.potencia_alocada_kw for v in self.sessoes)
        energia_total_kwh = 0

        print("\n==============================")
        print("CHARGE CORE - DASHBOARD SERS")
        print("==============================")
        print(f"Horário simulado: {hora}:00")
        print(f"Geração solar disponível: {solar_kw:.2f} kW")
        print(f"Potência da rede disponível: {self.potencia_rede_kw:.2f} kW")
        print(f"Potência total alocada: {potencia_total:.2f} kW")
        print(f"Sessões ativas: {len(self.sessoes)}")
        print("------------------------------")

        for veiculo in self.sessoes:
            energia_ciclo = veiculo.potencia_alocada_kw * (duracao_minutos / 60)
            energia_necessaria = self.energia_necessaria(veiculo)
            energia_entregue = min(energia_ciclo, energia_necessaria)
            veiculo.energia_recebida_kwh += energia_entregue
            energia_total_kwh += energia_entregue

            incremento_percentual = (energia_entregue / veiculo.capacidade_kwh) * 100
            veiculo.bateria_atual = min(veiculo.bateria_desejada, veiculo.bateria_atual + incremento_percentual)

            print(f"ID {veiculo.id} | {veiculo.modelo}")
            print(f"Usuário: {veiculo.usuario}")
            print(f"Prioridade: {veiculo.prioridade}")
            print(f"Potência alocada: {veiculo.potencia_alocada_kw:.2f} kW")
            print(f"Energia entregue no ciclo: {energia_entregue:.2f} kWh")
            print(f"Bateria atual: {veiculo.bateria_atual:.1f}%")
            print("------------------------------")

        energia_solar_usada = min(energia_total_kwh, solar_kw * (duracao_minutos / 60))
        energia_rede_usada = max(0, energia_total_kwh - energia_solar_usada)
        co2_evitado = energia_solar_usada * self.fator_emissao_rede_kgco2_kwh

        registro = {
            "timestamp": datetime.now().isoformat(),
            "hora_simulada": hora,
            "duracao_minutos": duracao_minutos,
            "geracao_solar_kw": solar_kw,
            "energia_total_kwh": round(energia_total_kwh, 2),
            "energia_solar_usada_kwh": round(energia_solar_usada, 2),
            "energia_rede_usada_kwh": round(energia_rede_usada, 2),
            "co2_evitado_kg": round(co2_evitado, 2),
            "sessoes": [
                {
                    "id": v.id,
                    "usuario": v.usuario,
                    "modelo": v.modelo,
                    "bateria_atual": round(v.bateria_atual, 1),
                    "prioridade": v.prioridade,
                    "potencia_alocada_kw": v.potencia_alocada_kw,
                    "energia_recebida_kwh": round(v.energia_recebida_kwh, 2)
                }
                for v in self.sessoes
            ]
        }

        self.historico.append(registro)

        print("\nResumo sustentável do ciclo:")
        print(f"Energia total entregue: {energia_total_kwh:.2f} kWh")
        print(f"Energia solar utilizada: {energia_solar_usada:.2f} kWh")
        print(f"Energia da rede utilizada: {energia_rede_usada:.2f} kWh")
        print(f"CO2 evitado estimado: {co2_evitado:.2f} kg")
        print("==============================")

    def exportar_relatorio_json(self):
        arquivo = "relatorio_charge_core_sers.json"
        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump(self.historico, f, indent=4, ensure_ascii=False)
        print(f"\nRelatório exportado: {arquivo}")

    def executar_demo(self):
        print("\nExecutando cenário automático da prova de conceito...")
        self.adicionar_veiculo("Morador A", "BYD Dolphin", 35, 80, 44.9, "alta")
        self.adicionar_veiculo("Morador B", "Volvo EX30", 50, 90, 69.0, "media")
        self.adicionar_veiculo("Visitante C", "Renault Kwid E-Tech", 25, 70, 26.8, "baixa")
        self.simular_ciclo_recarga(hora=12, duracao_minutos=30)
        self.simular_ciclo_recarga(hora=19, duracao_minutos=30)
        self.exportar_relatorio_json()

    def menu(self):
        while True:
            print("\n========== CHARGE CORE - SERS ==========")
            print("1 - Adicionar veículo")
            print("2 - Simular ciclo de recarga")
            print("3 - Executar demonstração automática")
            print("4 - Exportar relatório JSON")
            print("5 - Sair")
            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                usuario = input("Usuário/unidade: ")
                modelo = input("Modelo do veículo: ")
                bateria_atual = float(input("Bateria atual (%): "))
                bateria_desejada = float(input("Bateria desejada (%): "))
                capacidade_kwh = float(input("Capacidade da bateria (kWh): "))
                prioridade = input("Prioridade (alta/media/baixa): ").lower()
                self.adicionar_veiculo(usuario, modelo, bateria_atual, bateria_desejada, capacidade_kwh, prioridade)

            elif opcao == "2":
                hora = int(input("Hora simulada (0 a 23): "))
                duracao = int(input("Duração do ciclo em minutos: "))
                self.simular_ciclo_recarga(hora, duracao)

            elif opcao == "3":
                self.executar_demo()

            elif opcao == "4":
                self.exportar_relatorio_json()

            elif opcao == "5":
                print("Encerrando CHARGE CORE.")
                break

            else:
                print("Opção inválida.")


if __name__ == "__main__":
    sistema = ChargeCoreSERS()
    sistema.menu()
