def lerp(A,B,t):
    """Gives value between A and B."""
    return A+(B-A)*t

def getIntersection(l, b):
    A, B = l
    P, Q = b
    
    a1 = B[1] - A[1]
    b1 = A[0] - B[0]
    c1 = A[1]*B[0] - A[0]*B[1]
    
    a2 = Q[1] - P[1]
    b2 = Q[0] - P[0]
    c2 = P[1]*Q[0] - P[0]*Q[1]
    
    topx = b1*c2 - b2*c1
    topy = c1*a2 - c2*a1
    bottom = a1*b2 - a2*b1
    
    if bottom:
        x, y = topx/bottom, topy/bottom
        if A[0] != B[0]:
            offset = (x - A[0]) / (B[0] - A[0])
        else:
            offset = (x - A[1]) / (B[1] - A[1])
        if  0 <= offset <= 1:
            return {
                "x": x,
                "y": y,
                "offset": offset
        }
    return None

def length(pos,targ):
    return ((pos[0] - targ[0])**2 + (pos[0] - targ[0]))**0.5