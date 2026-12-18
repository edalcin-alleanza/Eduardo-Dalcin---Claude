#!/usr/bin/env python3
"""Sugere o preço de venda de uma peça nova da Joy to Joy a partir do custo.

Uso: python3 sugerir_preco.py <custo> [<custo> ...]

A curva vem dos produtos ativos do Bling (~200 peças avulsas com custo
cadastrado, dez/2026): preço ≈ 14,77 × custo^0,605. Na prática o markup cai
conforme o custo sobe (≈4x em peças de R$ 25, ≈3,2x em R$ 50, ≈2,5x em R$ 90).
O preço sai arredondado para o valor terminado em 9,90 mais próximo, com uma
faixa de ±R$ 15 (o desvio que a loja pratica entre peças de mesmo custo).
Confira sempre com peças parecidas: mesmo modelo em outra cor = mesmo preço.
"""
import sys

A, B = 14.77, 0.605  # preço = A * custo ** B
DESVIO = 15.0


def final_990(valor: float) -> float:
    """Arredonda para o valor terminado em 9,90 mais próximo (ex.: 152 -> 149,90)."""
    return round(max(round((valor - 9.9) / 10) * 10 + 9.9, 9.9), 2)


def sugerir(custo: float) -> dict:
    bruto = A * custo ** B
    sugerido = final_990(bruto)
    return {
        "custo": custo,
        "sugerido": sugerido,
        "markup": sugerido / custo,
        "faixa": (final_990(bruto - DESVIO), final_990(bruto + DESVIO)),
    }


def brl(v: float) -> str:
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        s = sugerir(float(arg.replace(",", ".")))
        lo, hi = s["faixa"]
        print(f"custo {brl(s['custo'])} -> sugerido {brl(s['sugerido'])} "
              f"(markup {s['markup']:.2f}x; faixa praticada {brl(lo)} a {brl(hi)})")
