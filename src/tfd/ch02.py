from ._registry import add_equation

# Traffic Density -------------------------------------------------
add_equation(
    key="traffic_density",
    chapter=2,
    number="2.1",
    name="Traffic Density",
    latex=r"\rho(x, t) = \frac{\Delta N_x(t)}{\Delta x}",  
)

def traffic_density(delta_N, delta_x):
    """Traffic Density. Eq. 2.1 in the book.

    delta_N - the number of vehicles on a road segment delta x at a given time t
    delta_x - Length of road segment
    returns - traffic density (vehicles/<units of delta_x>)
    """
    return delta_N / delta_x