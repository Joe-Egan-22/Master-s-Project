'''
nr_solver.py

Script to solve an ODE using a Newton-Raphson algorithm outputting the solution and its domain

Functions:


'''

import autograd as gr
import numpy as np
import matplotlib.pyplot as plt

W = 1

def bounds(settings, rel_dom):
    '''
    Formulates the different boundaries for the symmetron source

    Arguments:
        settings: Dict
        rel_dom: NumPy array

    Outputs:
        bound_dict: Dict
        
    '''

    hard = settings['variables']['rho']*np.heaviside(-rel_dom, 0) - 1
    soft = 25/2*(1-np.tanh(rel_dom/W)) - 1

    bound_dict = {'hard': hard, 'soft': soft}

    return bound_dict
    

def Fn(x, y, n, bound):
    '''
    Calculates the Fn function for Newton-Raphson
    '''

    h = (x[-1] - x[0]) / (n-1)
    ypp = (y[2:] - 2*y[1:-1] + y[:-2]) / h**2
    yp = (y[2:] - y[:-2]) / h
    return ypp + (2/x[1:-1])*yp - np.array(bound)[1:-1]*y[1:-1] - (y[1:-1])**3

def Fn_ext(x,y,n, bound):
    '''
    Calculates the Fn function for Newton-Raphson
    '''

    
    h = (x[-1] - x[0]) / (n-1)
    ypp = (y[2:] - 2*y[1:-1] + y[:-2]) / h**2
    yp = (y[2:] - y[:-2]) / h
    return ypp + (2/x[1:-1])*yp - bound[1:-1]*y[1:-1] - (y[1:-1])**3

def Fn_int(x,y,n, bound):
    '''
    Calculates the Fn function for Newton-Raphson
    '''

    
    h = (x[-1] - x[0]) / (n-1)
    ypp = (y[2:] - 2*y[1:-1] + y[:-2]) / h**2
    yp = (y[2:] - y[:-2]) / h
    return ypp + (2/x[1:-1])*yp - bound[1:-1]*y[1:-1] - (y[1:-1])**3

def get_domain(x0, xn, n):
    '''
    Gets the domain for the problem

    Arguments:
        Settings: Dict

    Outputs:
        dom: NumPy array
    '''

    x = np.linspace(x0, xn, int(n))

    return x

def nr_solve(settings, domain, lims, J, ext, tot, b_soft):
    '''
    Solves Newton-Raphson problem, outputs solution
    and domain

    Arguments:
        Settings: Dict

    Outputs:

    '''
    # Get n
    n = settings['variables']['n']
    
    # Define domain and a relative domain
    x = domain
    if tot == True:
        X = np.full(int(n), settings['variables']['b'])
    else:
        X = np.full(int(n/2), settings['variables']['b'])
    x_rel = x - X

    
    # Get boundaries
    boundaries = bounds(settings, x_rel)
    hard = boundaries['hard']
    soft = boundaries['soft']


    # Define guess and next iteration
    if tot == True:
        yg = np.linspace(lims[0], lims[1], int(n))
        yn = yg.copy()

    else:
        yg = np.linspace(lims[0], lims[1], int(n/2))
        yn = yg.copy()

    # Iterative NR method
    for i in range(settings['NR_coeffs']['N_max']):
        if ext == True:
            if b_soft == True:
                Fy = Fn(x,yg,n/2, soft)
            else:
                Fy = Fn(x,yg,n/2, hard)


        elif tot == True:
            if b_soft == True:
                Fy = Fn(x,yg,n, soft)
            else:
                Fy = Fn(x, yg, n, hard)
        
        else:
            if b_soft == True:
                Fy = Fn(x,yg,n/2, soft)
            else:
                Fy = Fn(x,yg,n/2, hard)

        
        Jy = J(yg)

        delta_y = np.linalg.solve(Jy[:,1:-1], -Fy)
        yn[1:-1] = yg[1:-1] + delta_y
        if np.linalg.norm(delta_y) < settings['NR_coeffs']['tol']:
            print(f"Converged in {i+1} iterations")
            break
        else:
            yg = yn

    sol = yn

    return sol

def combine(settings, do_tot, soft):
    '''
    Combines interior and exterior solutions for Newton Raphson and returns full solution

    Arguments:

    Outputs:
    '''
    n = settings['variables']['n']
    # Define a Jacobian function

    dom_in = get_domain(settings['variables']['x0'], settings['variables']['b'], n/2)
    J_int = gr.jacobian(lambda y: Fn(dom_in, y, n/2, soft))
    lim_in = (settings['B_coeffs']['y0'], settings['B_coeffs']['yb'])

    dom_out = get_domain(settings['variables']['b'], settings['variables']['xn'], n/2)
    J_ext = gr.jacobian(lambda y: Fn(dom_out, y, n/2, soft))
    lim_out = (settings['B_coeffs']['yb'], settings['B_coeffs']['yn'])


    interior = nr_solve(settings, dom_in, lim_in, J_int, ext=False, tot=False, b_soft = soft)
    exterior = nr_solve(settings, dom_out, lim_out, J_ext, ext=True, tot=False, b_soft = soft)
    sol = np.concatenate((interior, exterior))

    
    if do_tot == True:
        dom = get_domain(settings['variables']['x0'], settings['variables']['xn'], n)
        J_tot = gr.jacobian(lambda y: Fn(dom, y, n, soft))
        lim_tot = (settings['B_coeffs']['y0'], settings['B_coeffs']['yn'])
        total = nr_solve(settings, dom, lim_tot, J_tot, ext=False, tot=True, b_soft = soft)

        nr_sol = {'domain': dom, 'solution': total, 'width': W}

    else:
        dom = np.concatenate((dom_in, dom_out))

        nr_sol = {'domain': dom, 'solution':sol, 'width': W}

    return nr_sol


'''
Spare code to produce a plot of the NR SOLUTION OF SPHERICALLY SYMMETRIC CASE ONLY


from config import settings
X = np.full(settings['variables']['n'], 5)
x = get_domain(1e-9, 10, 100)
boundaries = bounds(settings, (x - X))
soft = boundaries['hard']

import matplotlib.pyplot as plt

plt.plot(x, soft)
plt.title("Newton-Raphson Solution for spherical symmetron")
plt.xlabel("x")
plt.ylabel(r"$\chi$")
plt.axvline(5, color = 'red', linestyle = '--', label = "Source boundary")
plt.legend()
plt.grid()
#plt.show()

print(soft[1:-1])
'''