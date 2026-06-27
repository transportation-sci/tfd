import matplotlib.pyplot as plt
from ._registry import EQUATIONS

def show(key):
    """Render one equation, typeset, in a matplotlib figure."""
    if key not in EQUATIONS:
        print(f"I don't know an equation called '{key}'.")
        print("Try tfd.list_equations() to see what's available.")
        return

    eq = EQUATIONS[key]

    fig = plt.figure(figsize=(7, 1.4))
    fig.text(0.5, 0.55, f"${eq['latex']}$", fontsize=28, ha="center", va="center")
    fig.text(0.5, 0.08, f"Eq. {eq['number']} — {eq['name']} (Ch. {eq['chapter']})",
              fontsize=18, ha="center", color="gray")
    plt.axis("off")   
    plt.show()


def list_equations():
    """Print the name of every equation currently registered."""
    if not EQUATIONS:
        print("No equations registered yet.")
        return
    for key, eq in EQUATIONS.items():
        print(f"{key}  ->  Eq. {eq['number']} ({eq['name']}, Ch. {eq['chapter']})")