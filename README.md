# CHARGE CORE — Sprint 2 SERS

## Prova de Conceito Funcional

O **CHARGE CORE** é um protótipo funcional simulado para gerenciamento inteligente de recarga de veículos elétricos, desenvolvido como prova de conceito para a Sprint 2 da disciplina de SERS.

A proposta demonstra como uma estação de recarga pode utilizar dados de geração solar, demanda dos veículos conectados e regras de prioridade para distribuir potência de forma eficiente, reduzindo o uso da rede elétrica e incentivando o aproveitamento de energia renovável.

---

## 1. Objetivo do Projeto

O objetivo desta Sprint é comprovar a viabilidade técnica inicial da solução proposta, demonstrando uma funcionalidade operacional ligada à mobilidade elétrica, eficiência energética e sustentabilidade.

O sistema simula:

- Cadastro de veículos elétricos conectados;
- Geração solar disponível conforme horário;
- Distribuição inteligente de potência;
- Priorização de sessões de recarga;
- Cálculo de energia entregue;
- Estimativa de energia solar utilizada;
- Estimativa de CO2 evitado;
- Geração de relatório em JSON.

---

## 2. Problema Trabalhado

Com o crescimento da mobilidade elétrica, condomínios, empresas e estacionamentos passam a ter o desafio de gerenciar múltiplos veículos carregando ao mesmo tempo.

Sem controle inteligente, a recarga simultânea pode gerar:

- Sobrecarga na infraestrutura elétrica;
- Maior consumo no horário de pico;
- Uso ineficiente da energia disponível;
- Falta de rastreabilidade do consumo;
- Dificuldade de comprovar economia e sustentabilidade.

O CHARGE CORE propõe uma camada de inteligência para organizar esse processo.

---

## 3. Solução Proposta

A solução desenvolvida é uma prova de conceito simulada em Python. Ela representa um sistema capaz de tomar decisões operacionais com base em:

- Potência máxima da estação;
- Energia solar disponível;
- Energia complementar da rede elétrica;
- Quantidade de veículos conectados;
- Prioridade de recarga de cada usuário;
- Estado atual da bateria;
- Meta de carga desejada.

A partir desses dados, o sistema distribui potência entre os veículos, calcula energia entregue e gera indicadores ambientais.

---

## 4. Arquitetura do Sistema

```text
Usuário / Operador
        |
        v
Menu Interativo CHARGE CORE
        |
        v
Módulo de Sessões de Recarga
        |
        v
Módulo de Geração Solar Simulada
        |
        v
Módulo de Controle Inteligente de Potência
        |
        v
Módulo de Indicadores Sustentáveis
        |
        v
Relatório JSON
```

---

## 5. Componentes Utilizados

### Linguagem

O protótipo foi desenvolvido em **Python**, por ser uma linguagem simples, legível e adequada para simulações, prototipagem e análise de dados.

### Simulação de geração solar

A geração solar é simulada com base em uma curva horária. A produção é maior entre o fim da manhã e o início da tarde, representando o comportamento esperado de um sistema fotovoltaico.

Exemplo:

```python
12h -> maior geração solar
19h -> geração solar inexistente ou muito baixa
```

### Controle de potência

A estação possui uma potência máxima definida. O sistema soma a geração solar disponível com a potência da rede, respeitando o limite máximo da estação.

A distribuição considera prioridade:

- Alta prioridade: peso 3;
- Média prioridade: peso 2;
- Baixa prioridade: peso 1.

Dessa forma, o sistema evita distribuir energia de maneira descontrolada e prioriza usuários com maior necessidade.

---

## 6. Relação com Energias Renováveis e Sustentabilidade

O CHARGE CORE está diretamente conectado aos conceitos de energias renováveis e sustentabilidade porque simula o uso de energia solar para alimentar parte das recargas.

A lógica do sistema busca:

- Maximizar o uso da energia solar disponível;
- Reduzir dependência da rede elétrica;
- Evitar sobrecarga na infraestrutura;
- Medir energia renovável utilizada;
- Estimar redução de emissões de CO2;
- Gerar dados para tomada de decisão energética.

A estimativa de CO2 evitado é calculada considerando a energia solar utilizada no ciclo e um fator de emissão estimado para a energia da rede.

```text
CO2 evitado = Energia solar utilizada x Fator de emissão da rede
```

---

## 7. Funcionalidades Implementadas

### 7.1 Cadastro de veículos

O operador pode cadastrar veículos informando:

- Usuário ou unidade;
- Modelo do veículo;
- Bateria atual;
- Bateria desejada;
- Capacidade da bateria;
- Prioridade da recarga.

### 7.2 Simulação de ciclo de recarga

O sistema permite simular ciclos informando:

- Hora do dia;
- Duração em minutos.

Com isso, calcula:

- Geração solar disponível;
- Potência alocada para cada veículo;
- Energia entregue;
- Atualização do nível de bateria.

### 7.3 Demonstração automática

O sistema possui uma opção de demonstração automática com três veículos:

- BYD Dolphin;
- Volvo EX30;
- Renault Kwid E-Tech.

A demonstração executa dois cenários:

- Recarga às 12h, com alta geração solar;
- Recarga às 19h, com baixa ou nenhuma geração solar.

Isso permite comparar o impacto do horário na eficiência energética.

### 7.4 Relatório JSON

O sistema gera um arquivo `relatorio_charge_core_sers.json` contendo os dados operacionais da simulação, como:

- Energia total entregue;
- Energia solar utilizada;
- Energia da rede utilizada;
- CO2 evitado;
- Sessões de recarga;
- Potência alocada por veículo.

---

## 8. Como Executar

### Pré-requisitos

Ter o Python instalado na máquina.

Versão recomendada:

```text
Python 3.10 ou superior
```

### Passo a passo

Clone o repositório:

```bash
git clone LINK_DO_REPOSITORIO
```

Acesse a pasta:

```bash
cd charge-core-sers-sprint2
```

Execute o sistema:

```bash
python charge_core_sers.py
```

No menu, escolha:

```text
3 - Executar demonstração automática
```

---

## 9. Exemplo de Uso

Ao executar a demonstração automática, o sistema cadastra três veículos e simula dois ciclos de recarga.

Exemplo de saída:

```text
CHARGE CORE - DASHBOARD SERS

Horário simulado: 12:00
Geração solar disponível: 62.00 kW
Potência da rede disponível: 40.00 kW
Potência total alocada: 80.00 kW
Sessões ativas: 3

Energia total entregue: 40.00 kWh
Energia solar utilizada: 31.00 kWh
Energia da rede utilizada: 9.00 kWh
CO2 evitado estimado: 13.95 kg
```

---

## 10. Dados Gerados pelo Sistema

O sistema gera dados simulados, mas tecnicamente fundamentados, permitindo avaliar:

- Consumo energético por veículo;
- Distribuição de potência;
- Participação da energia solar;
- Uso complementar da rede;
- Redução estimada de emissões.

Esses dados comprovam a aplicação prática da solução como prova de conceito.

---

## 11. Viabilidade Técnica

A prova de conceito demonstra que é tecnicamente viável implementar uma solução de gerenciamento inteligente de recarga utilizando:

- Dados de geração renovável;
- Regras de controle de potência;
- Priorização de usuários;
- Simulação de consumo;
- Relatórios operacionais.

Em uma versão real, o sistema poderia ser integrado a:

- Medidores inteligentes;
- Inversores solares;
- Carregadores veiculares;
- APIs de monitoramento;
- Plataformas de gestão de condomínio ou empresa.

---

## 12. Roteiro Resumido do Vídeo

O vídeo técnico deve ter até 5 minutos e pode seguir esta estrutura:

1. Apresentação do grupo e do problema;
2. Explicação da solução CHARGE CORE;
3. Demonstração do menu no terminal;
4. Execução da demonstração automática;
5. Explicação dos dados gerados;
6. Relação com energia renovável e sustentabilidade;
7. Conclusão sobre a viabilidade técnica.

Importante: o protagonismo deve ser dos integrantes do grupo, sem narração automatizada por IA.

---

## 13. Conclusão

O CHARGE CORE comprova, por meio de uma simulação funcional, a viabilidade inicial de uma solução inteligente para gerenciamento de recarga de veículos elétricos.

A prova de conceito demonstra que é possível combinar mobilidade elétrica, energia solar, controle de demanda e indicadores sustentáveis em uma única solução operacional, contribuindo para o uso mais eficiente da energia e para a redução do impacto ambiental.
