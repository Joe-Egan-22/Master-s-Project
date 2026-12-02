'''
config.py

Script containing dictionaries of all variables necessary for solvers
and plotting modules to function.

All changes should be made to this file only before running main.py

ALL EXCEPT THE ANALYTICAL SOLUTION WHICH MUST CURRENTLY BE EDITED IN THE analytical_sol.py FILE!

'''

import numpy as np

# Selection of solver(s) to output
solver_selection = {
    'FD_TW': False, # Variable determining if finite difference displayed alongside analytical solution for thin wall
    'NR_TW': False, # Variable determining if Newton Raphson displayed alongside analytical solution for thin wall
    'FD_Quad': False, # Variable determining if finite difference displayed alongside analytical solution for quadratic
    'NR_Soft': True, # Variable determining if soft-boundary Newton Raphson displayed alongside hard-boundary Newton-Raphson
    'NR_Quad': False # Variable determining if Newton Raphson displayed alongside analytical solution for quadratic approx.
}

# Dictionary containing desired labels for plots
graph_settings = {
    'title': 'Comparing Analytical and Numerical Solution',
    'xlabel': 'x',
    'ylabel': r'\chi (x)'
}

# Dictionary defining key variables for finite difference
variables = {
    'n': 100,    # Number of divisions
    'x0': 1e-9,    # Starting point,     
    'xn': 10,     # End point
    'e': 1e-9,   # Arbitrarily small division
    'rho': 25 # Density parameter
}

variables['b'] = (variables['xn'] - variables['x0'])/2 # Source boundary location

# Dictionary containing coefficients for LHS matrix in finite difference
y_matrix_A_coeffs = {
    'y_i-1/h2': 1,   # Term propto h^-2 in left off-diagonal element
    'y_i-1/hx': 0,   # Term propto hx^-1 in left off-diagonal element

    'y_i_const': -3/2,  # Constant term in diagonal element
    'y_i_hs': -1/2,      # Term propto the Heaviside function in diagonal element
    'y_i/h2': -2,      # Term propto h^-2 in diagonal element

    'y_i+1/h2': 1,    # Term propto h^-2 in right off-diagonal element
    'y_i+1/hx': 0     # Term propto hx^-1 in right off-diagonal element
}

# Dictionary containing coefficients for RHS vector in finite difference (FOR INSIDE THE SOURCE)
B_coeffs = {
    'const': 0,           # For constant term
    'hs': 0,              # For constant term propto Heaviside function
    'linear': 0,            # For linear term
    'quadratic':0,          # For quadratic term
    'y0': 1e-9,               # Fixed initial value
    'yb': 1/np.sqrt(50),    # Fixed field boundary value
    'yn': 1 - np.exp(-np.sqrt(2)*variables['xn'])     # Fixed final value (use if applicable)
}
# Dictionary containing coefficients and values necessary for the Newton Raphson solver
NR_coeffs = {
    'N_max': 30, # Maximum number of iterations allowed
    'tol': 1e-9,  # Tolerance of NR solver
    'width': 1 # Width parameter of soft boundary
}

# Dictionary containing all previous nested for convenience
settings = {
    "selection": solver_selection,
    "graph_settings": graph_settings,
    "variables": variables,
    "A_coeffs": y_matrix_A_coeffs,
    "B_coeffs": B_coeffs,
    "NR_coeffs": NR_coeffs
    }