gamma = 1.4
R = 287

def thrust_chamber(mdot, Tc, *args)
    global gamma, R
    A_t = (mdot*sqrt(gamma*R*Tc))
    return A_t
