import math

def sumaComplejos(a,b):
    real = a[0] + b[0]
    imaginaria = a[1] + b[1]
    return (real, imaginaria)

def restaComplejos(a,b):
    real = a[0] - b[0]
    imaginaria = a[1] - b[1]
    return (real, imaginaria)

def multiComplejos(a,b):
    real = a[0]*b[0] - a[1]*b[1]
    imaginaria = a[0]*b[1] + a[1]*b[0]
    return(real, imaginaria)

def divisionComplejos(a,b):
    den = b[0]**2 + b[1]**2
    real = (a[0]*b[0] + a[1]*b[1]) / den
    imaginaria = (a[1]*b[0] - a[0]*b[1]) / den
    return(real, imaginaria)

def moduloComplejos(a):
    return math.sqrt(a[0]**2 + a[1]**2)

def conjugadoComplejos(a):
    return (a[0], -a[1])

def cartpolarComplejos(a):
    r = moduloComplejos(a)
    theta = math.atan2(a[1], a[0])
    return(r, theta)

def polarcartComplejos(p):
    x = p[0] * math.cos(p[1])
    y = p[0] * math.sin(p[1])
    return(x,y)

def faseComplejos(a):
    return math.atan2(a[1], a[0])