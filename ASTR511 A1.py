#!/usr/bin/env python
# coding: utf-8

# ASSIGNMENT 1
# Rosalind Liang, V01085266
# 
# All of the code submitted here is exclusively my own work

# In[57]:


import numpy as np
import matplotlib.pyplot as plt


# In[104]:


#Wavelengths in angstroms
w_Ha, w_Hb, w_OIII, w_NII = 6563, 4861, 5007, 6585

def get_k(w):
    """This function takes wavelength in angstroms (w) and returns the value of k(w), using Rv = 3.1"""
    
    Rv = 3.1
    x = 1/(w/10000) # converting wavelength in angstroms to 1/wavelength in 1/um
    y = x-1.82
    a = 1 + .17699*y - .50447*y**2 - .02427*y**3 + .72085*y**4 + 0.01979*y**5 - .77530*y**6 + .32999*y**7
    b = 1.41338*y + 2.28305*y**2 + 1.07233*y**3 - 5.38434*y**4 - .62251*y**5 + 5.30269*y**6 - 2.09002*y**7
    
    xi = a + b/Rv
    k = xi*Rv
    
    return(k)

#Calculated k values
k_Ha, k_Hb, k_OIII, k_NII = get_k(w_Ha), get_k(w_Hb), get_k(w_OIII), get_k(w_NII)

#Printing answers
print('k(Hα) =', round(k_Ha,3), '\nk(Hβ) =', round(k_Hb, 3), '\nk(OIII) =', round(k_OIII,3), '\nk(NII) =', round(k_NII,3))


# In[105]:


#Observed fluxes in erg/s/cm^2
fo_Ha, fo_Hb, fo_OIII, fo_NII = 0.1884e-16, .0570e-16, 0.0683e-16, 0.0349e-16

#Calculating E(B-V)
E_BV = np.log10(2.85/(0.1884/0.0570))/(.4*(k_Ha - k_Hb))

def get_fi(fo, k):
    '''This function takes a wavelength's observed flux (fo) and corresponding k value
    and returns the intrinsic flux (fi)'''
    
    fi = fo*10**(.4*k*E_BV)
    
    return(fi)

#Calculated intrinsic fluxes
fi_Ha, fi_Hb, fi_OIII, fi_NII = get_fi(fo_Ha, k_Ha), get_fi(fo_Hb, k_Hb), get_fi(fo_OIII, k_OIII), get_fi(fo_NII, k_NII)

#Printing answers
print('f_int(Hα) =', round(fi_Ha,19), 'erg/s/cm^2',
      '\nf_int(Hβ) =', round(fi_Hb,19), 'erg/s/cm^2',
      '\nf_int(OIII) =', round(fi_OIII,19), 'erg/s/cm^2',
      '\nf_int(NII) =', round(fi_NII,19), 'erg/s/cm^2')

