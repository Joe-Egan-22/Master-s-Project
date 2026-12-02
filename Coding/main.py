import modules.fd_solver as fd_solver
import modules.graphing as graphing
import modules.analytical_sol as analytical
import modules.variable_checker as variable_check
import modules.nr_solver as nr_solver
from modules.config import settings

def main():

    # Perform variable check
    variable_check.check_n(settings)

    # Solutions and domains returned as dictionaries

    # This is the current best solution, found with NR on full spherically symmetric case
    true_sol = nr_solver.combine(settings, do_tot=True, soft=False) 

    # Thin-wall with finite diff and NR
    fd_sol_tw = fd_solver.solve(settings) 

    # Quadratic with finite difference
    fd_sol_quad = fd_solver.quad_correct(settings)

    # Soft boundary investiation compared to thin-wall ana.
    nr_sol_soft = nr_solver.combine(settings, do_tot=True, soft=True)

    # Analytical solutions and corresponding domains
    ana_sols = analytical.collect_sols(settings)

    # Plot numerical and analytical solution
    if settings['selection']['FD_TW'] == True:
        graphing.plot_sols(settings, ana_sols['Thin_Wall'], fd_sol_tw, "Comparing Thin-Wall Approximation with Finite Difference")

    if settings['selection']['NR_TW'] == True:
        graphing.plot_sols(settings, ana_sols['Thin_Wall'], true_sol, "Comparing Thin-Wall Approximation with Newton Raphson")

    if settings['selection']['FD_Quad'] == True:
        graphing.plot_sols(settings, ana_sols['Quadratic'], fd_sol_quad, "Comparing Quadratic Approximation with Finite Difference")
    
    if settings['selection']['NR_Soft'] == True:
        graphing.plot_sols(settings, nr_sol_soft, true_sol, f"Soft Boundary (width {nr_sol_soft['width']}) Against Previous Newton-Raphson (n = {settings['variables']['n']})")

    if settings['selection']['NR_Quad'] == True:
        graphing.plot_sols(settings, ana_sols['Quadratic'], true_sol, f"Comparing Quadratic Approximation with Newton Raphson")
    

    return true_sol


if __name__ == '__main__':
    main()