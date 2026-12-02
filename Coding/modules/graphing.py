'''
graphing.py

Script creates a figure and plots a solution against a domain

Functions:
    plot_data(settings, sol)
'''

import matplotlib.pyplot as plt
import numpy as np


def plot_sols(settings, ana_sol, num_sol, title):
    '''
    Creates a figure and plots solution against domain.

    Arguments:
        settings: Dict
        sol: Dict

    Outputs:
        fig: Pyplot figure
    '''
    n = settings['variables']['n']

    fig, ax = plt.subplots(nrows=2, ncols=1)
    fig.subplots_adjust(hspace=0.5)

    ax[0].set_title(title)
    ax[0].set_xlabel(settings['graph_settings']['xlabel'])
    ax[0].set_ylabel(settings['graph_settings']['ylabel'])

    # Plot numerical and analytical solution
    if settings['selection']['NR_Soft'] == True:
        ax[0].plot(num_sol['domain'], num_sol['solution'], label = 'Hard boundary')
        ax[0].plot(ana_sol['domain'], ana_sol['solution'], label = 'Soft boundary')

    else:
        ax[0].plot(num_sol['domain'], num_sol['solution'], label = f'Numerical solution (n = {n})')
        ax[0].plot(ana_sol['domain'], ana_sol['solution'], label = 'Analytical solution')




    # Plot vertical line indicating arbitrary source boundary position
    ax[0].axvline(settings['variables']['b'], color = 'r', linestyle = '--')

    ax[0].legend(loc = 'upper left')


    error = (num_sol['solution'] - ana_sol['solution'])


    ax[1].set_title("Deviation w.r.t numerical solution")
    ax[1].plot(num_sol['domain'], error)


    plt.show()

    return fig