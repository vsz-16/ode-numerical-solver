# ODE Numerical Solver

Solucionador numérico interativo em linha de comando (CLI) para Equações Diferenciais Ordinárias (EDOs) de 1ª ordem do tipo $y' = f(x, y)$, desenvolvido em Python para comparação de precisão e erro de truncamento entre métodos numéricos.

## Métodos Implementados
- **Método de Euler** — $O(h)$
- **Runge-Kutta de 2ª Ordem (RK2 / Heun)** — $O(h^2)$
- **Runge-Kutta de 3ª Ordem (RK3)** — $O(h^3)$
- **Runge-Kutta de 4ª Ordem (RK4)** — $O(h^4)$

## Funcionalidades
- Leitura de expressões matemáticas em linguagem natural (ex.: `x - 2y + 1`, `x^2 + y`) convertidas dinamicamente via **SymPy**.
- Tabelas formatadas no terminal com passo $h$ e valores aproximados de $(x_i, y_i)$.
- Menu interativo que permite testar e comparar diferentes métodos sobre a mesma EDO sem redigitar os parâmetros.

## Tecnologias
- Python 3
- NumPy
- SymPy

## Como executar
```bash
pip install -r requirements.txt
python main.py