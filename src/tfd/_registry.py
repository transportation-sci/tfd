EQUATIONS = {}

def add_equation(key, chapter, number, name, latex):
    """Add one equation's info to the EQUATIONS dictionary.

    key     - short name
    chapter - book chapter number, e.g. 12
    number  - book equation number, e.g. "12.5"
    name    - human-readable title
    latex   - the equation written in LaTeX, copied to match the book
    """
    EQUATIONS[key] = {
        "chapter": chapter,
        "number": number,
        "name": name,
        "latex": latex,
    }