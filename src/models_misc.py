import numpy as np
from scipy.spatial import Delaunay
from scipy.spatial.distance import pdist, squareform, cdist
from scipy.interpolate import LinearNDInterpolator

from config import FLOOR_RE, FLOOR_FR, FLOOR_WE

__all__ = [
    'benyahia2005', 'ribeiro2010', 'gas_props', 'water_props', 'temps_estimator',
    'liquid_holdup', 'eff_surf_area', 'calculate_G_cond', 'htu_m', 'output_gas_composition',
    'log_mean', 'heat_transfer_coefficient', 'mass_transfer_coefficient',
    'mass_balance_flow_rates', 'energy_balance_temperatures',
    'h_vap', 'gas_enthalpy', 'cp_vap'
  ]


# Shomate Coefficients [A, B, C, D, E] for J/mol·K (used by gas_props and gas_enthalpy)
_SHOMATE = {
  'N2':  [26.092, 8.2188, -1.9761, 0.1592, 0.0444],
  'H2O': [30.092, 6.8325, 6.7934, -2.5345, 0.0821],
  'CO2': [24.997, 55.186, -33.691, 7.9483, -0.1366],
  'O2':  [29.659, 6.1372, -1.1865, 0.0957, -0.2196]
}

# Species data: Molar Mass (kg/mol), Sutherland C, mu0 (Pa·s), T0 (K), k0 (W/m·K)
_SPECIES_DATA = {
  'N2':  {'M': 0.02801, 'C': 111, 'mu0': 1.781e-5, 'T0': 288, 'k0': 0.024, 'V': 17.9},
  'H2O': {'M': 0.01802, 'C': 961, 'mu0': 1.12e-5,  'T0': 350, 'k0': 0.018, 'V': 12.7},
  'CO2': {'M': 0.04401, 'C': 240, 'mu0': 1.48e-5,  'T0': 293, 'k0': 0.014, 'V': 26.9},
  'O2':  {'M': 0.03199, 'C': 127, 'mu0': 2.018e-5, 'T0': 292, 'k0': 0.024, 'V': 16.6}
}

# Water latent heat: h_vap(T) = _H_VAP_0C − _H_VAP_TC·T  [J/kg], valid 0–200 °C (<0.5% error)
_H_VAP_0C = 2500.8e3
_H_VAP_TC = 2.36e3


############################################################################################
def h_vap(T):
  """
  Latent heat of vaporization of water [J/kg] at temperature T [°C].

  Linear fit of IAPWS saturation data (2500.8 kJ/kg at 0 °C, 2257 kJ/kg at
  100 °C); accurate to <0.5% over 0–200 °C.
  """
  return _H_VAP_0C - _H_VAP_TC * np.asarray(T, dtype=float)


############################################################################################
def gas_enthalpy(χ_CO2, χ_H2O, χ_O2, T):
  """
  Gas mixture mass enthalpy [J/kg] with reference temperature T_ref = 0 °C
  (Spec §B-Type Rules, overall energy balance).

  Dry species:  h_k(T) = Cp_k(T) · T          (Shomate Cp, molar → mass basis)
  Water vapor:  h(T)  = Cp_L(T) · T + h_vap(T) (Cp_L clamped to the
                water_props validity range [10, 100] °C — the correlation
                extrapolates wildly above 100 °C and the vapor sensible term
                is insensitive to the clamp: <0.5% total enthalpy error)

  Returns h_G such that Q̇ = G_G · h_G is the enthalpy flow of the gas stream.
  """
  χ_CO2 = np.asarray(χ_CO2, dtype=float)
  χ_H2O = np.asarray(χ_H2O, dtype=float)
  χ_O2 = np.asarray(χ_O2, dtype=float)
  T = np.asarray(T, dtype=float)

  T_K = T + 273.15
  t = T_K / 1000.0
  χ_N2 = 1.0 - χ_CO2 - χ_H2O - χ_O2

  # Mixture molar mass and species mass fractions
  M = χ_CO2 * _SPECIES_DATA['CO2']['M'] + χ_H2O * _SPECIES_DATA['H2O']['M'] \
      + χ_O2 * _SPECIES_DATA['O2']['M'] + χ_N2 * _SPECIES_DATA['N2']['M']
  w = {g: χ * _SPECIES_DATA[g]['M'] / M
       for g, χ in [('CO2', χ_CO2), ('H2O', χ_H2O), ('O2', χ_O2), ('N2', χ_N2)]}

  # Per-species molar Cp → mass basis, sensible enthalpy vs T_ref = 0 °C
  h_dry = np.zeros_like(T)
  for g in ('CO2', 'O2', 'N2'):
    A, B, C, D, E = _SHOMATE[g]
    cp_molar = A + B * t + C * t**2 + D * t**3 + E / (t**2)
    h_dry = h_dry + w[g] * (cp_molar / _SPECIES_DATA[g]['M']) * T

  cp_L = water_props(T=np.clip(T, 10.0, 100.0), props=['Cp'])
  h_H2O = w['H2O'] * (cp_L * T + h_vap(T))

  return h_dry + h_H2O


############################################################################################
def cp_vap(T):
  """
  Water-vapor mass isobaric heat capacity [J/kg·K] (Shomate, 273–2000 K).
  Used by the Ackermann suction correction (sliced solver).
  """
  T = np.asarray(T, dtype=float)
  A, B, C, D, E = _SHOMATE['H2O']
  t = (T + 273.15) / 1000.0
  cp_molar = A + B * t + C * t**2 + D * t**3 + E / (t**2)
  return cp_molar / _SPECIES_DATA['H2O']['M']


############################################################################################
def log_mean(val1, val2, eps=1e-6):
    """
    Calculate log-mean of two arrays, handling edge cases.
    
    Log-mean is defined as: (val1 - val2) / ln(val1/val2)
    
    Falls back to arithmetic mean when values are nearly equal.
    
    Args:
        val1: First value or array
        val2: Second value or array
        eps: Small value to prevent division by zero
    
    Returns:
        Log-mean value(s)
    """
    val1 = np.asarray(val1, dtype=float)
    val2 = np.asarray(val2, dtype=float)
    
    # Detect when BOTH values are near zero (the problematic case)
    both_near_zero = (np.abs(val1) < eps) & (np.abs(val2) < eps)
    
    # Handle zero/negative values
    val1_safe = np.where(val1 <= eps, eps, val1)
    val2_safe = np.where(val2 <= eps, eps, val2)
    
    Δ = val1 - val2
    Δ_safe = np.where(np.abs(Δ) < eps, eps, Δ)
    
    # Suppress warnings during calculation - we handle edge cases explicitly
    with np.errstate(divide='ignore', invalid='ignore'):
        ratio = val1_safe / val2_safe
        lm = Δ_safe / np.log(ratio)
    
    # Fallback to arithmetic mean when values are nearly equal
    lm = np.where(np.abs(Δ) < eps, (val1 + val2) / 2, lm)
    
    # Override with 0 when both values are near zero (no flow/temperature difference)
    lm = np.where(both_near_zero, 0.0, lm)
    
    return lm

############################################################################################
def benyahia2005(D, D_p, phi_s, **kwargs): # void fraction
  """
  Calculate mean void fraction of a packed bed using Benyahia & O'Neill equation
  https://doi.org/10.1080/02726350590922242
  """

  ε = ε_eff
  valid = (
    (D/D_p > 1.5) & (D/D_p < 50)            # benyahia2005, p. 10
    & (phi_s > 0.42)                        # benyahia2005, p. 10
    
  )

  ε = 0.1504 + 0.2024 / phi_s + 1.0814 / (D / D_p + 0.1226)**2  # mean void fraction, eq. (4)
  ε_array = np.where(valid, ε, np.nan)

  return { 'ε': ε_array }

############################################################################################
def ribeiro2010(D, D_p, phi_s, **kwargs): # void fraction
  """
  Calculate mean void fraction of a packed bed using Ribeiro et al. equation
  https://doi.org/10.1080/02726350590922242
  """

  ε = ε_eff
  valid = (
    (phi_s > 0.95) &                        # assumed
    (D/D_p >= 2) & (D/D_p <= 19)            # ribeiro2010
  )

  ε = 0.373 + 0.917 + np.exp(-0.824 * D / D_p)  # mean void fraction
  ε_array = np.where(valid, ε, np.nan)

  return { 'ε': ε_array }

############################################################################################
def gas_props(χ_CO2, χ_H2O, χ_O2, T, P=101325, props=['ρ', 'μ', 'λ', 'Cp', 'M', 'd', 'Pr'], **kwargs):
  """
  Vectorized property calculator for flue gas mixtures.

  Args:
    χ_...: np.arrays of mole fractions for components.
    T (np.array): Temperature in Degrees Celcius.
    P (float/np.array): Pressure in Pascals.
    props (list): Properties to return ['ρ', 'μ', 'Cp', ...].

  Returns:
    dict: Requested properties as NumPy arrays.
  """
  # Defensive Conversion to NumPy Arrays
  χ_CO2 = np.asarray(χ_CO2)
  χ_H2O = np.asarray(χ_H2O)
  χ_O2 = np.asarray(χ_O2)
  T = np.asarray(T)
  P = np.asarray(P) # Handles both scalar 101325 and arrays

  R = 8.314
  T_K = T + 273.15
  t = T_K / 1000.0
  χ_N2 = 1.0 - χ_CO2 - χ_H2O - χ_O2
  components = {'CO2': χ_CO2, 'H2O': χ_H2O, 'O2': χ_O2, 'N2': χ_N2}

  shomate = _SHOMATE
  species_data = _SPECIES_DATA

  results = {}
  M = sum(components[gas] * species_data[gas]['M'] for gas in components)
  results['M'] = M

  # 1. Density (Ideal Gas Law)
  if 'ρ' in props:
    results['ρ'] = (P * M) / (R * T_K)

  # 2. Viscosity (Wilke Mixing Rule)
  if 'μ' in props or 'Pr' in props:
    # Calculate pure component viscosities using Sutherland's Law
    mus = {g: species_data[g]['mu0'] * ((species_data[g]['T0'] + species_data[g]['C']) /
            (T_K + species_data[g]['C'])) * (T_K / species_data[g]['T0'])**1.5
            for g in components}

    mix_mu = np.zeros_like(T_K, dtype=float)
    for i in components:
      phi_sum = 0
      for j in components:
        # Wilke interaction parameter
        num = (1 + (mus[i]/mus[j])**0.5 * (species_data[j]['M']/species_data[i]['M'])**0.25)**2
        den = (8 * (1 + species_data[i]['M']/species_data[j]['M']))**0.5
        phi_sum += components[j] * (num / den)
      mix_mu += (components[i] * mus[i]) / phi_sum
    results['μ'] = mix_mu

  # 3. Thermal Conductivity (Simplified T-scaling)
  if 'λ' in props:
    results['λ'] = sum(components[g] * species_data[g]['k0'] * (T_K / 273.15)**1.03 for g in components)

  # 4. Specific Heat (Cp) - Mass Basis
  mix_cp_molar = np.zeros_like(T_K)
  for g, frac in components.items():
    A, B, C, D, E = shomate[g]
    cp_species = A + B*t + C*(t**2) + D*(t**3) + E/(t**2)
    mix_cp_molar += frac * cp_species
  results['Cp'] = mix_cp_molar / M  # Convert J/mol-K to J/kg-K

  # 5. Effective Multicomponent Mass Diffusion Coefficient (Wilke Equation)
  if 'd' in props:
    P_bar = P / 100000.0  # Convert Pascals to bar for the FSG formula
    gases = list(components.keys())
    
    # Precompute all binary pairs using Fuller formula
    d_binary = {}
    for i in range(len(gases)):
      for j in range(i + 1, len(gases)):
        g1, g2 = gases[i], gases[j]
        M1, M2 = species_data[g1]['M'] * 1000.0, species_data[g2]['M'] * 1000.0 # g/mol
        V1, V2 = species_data[g1]['V'], species_data[g2]['V']
        
        # Fuller (FSG) empirical equation outputting cm2/s
        # Reduced molecular weight M_AB = 2*M1*M2/(M1+M2) — the factor 2 is
        # required by the FSG correlation; without it every binary D is √2× high
        d_cm2_s = (0.00143 * (T_K**1.75)) / (P_bar * (2*M1*M2 / (M1 + M2))**0.5 * (V1**(1/3) + V2**(1/3))**2)
        d_m2_s = d_cm2_s * 1e-4  # Convert cm2/s to m2/s
        
        d_binary[(g1, g2)] = d_m2_s
        d_binary[(g2, g1)] = d_m2_s

    # Compute effective diffusion coefficient for each gas into the rest of the mixture
    d_eff = {}
    for i in gases:
      sum_j = np.zeros_like(T_K, dtype=float)
      for j in gases:
        if i == j:
          continue
        
        denom = np.where(components[j] == 0, 1e-20, components[j]) # Avoid division by zero if a component mole fraction drops to exactly 0
        sum_j += denom / d_binary[(i, j)]
      
      d_eff[i] = (1.0 - components[i]) / sum_j # Wilke formula for effective diffusion
      d_eff[i] = np.where(components[i] >= 1.0, 0.0, d_eff[i]) # Handle extreme case where component i is 1.0 (pure gas limit)
      
    results['d'] = d_eff['H2O']

  # 6. Prandtl number
  if 'Pr' in props:
    # Standard engineering polynomial approximations for dilute gases
    # Form: λ_gas = A + B*T + C*T^2 + D*T^3  [W/(m*K)]
    λ_coeff = {
      'CO2': [-0.01171, 7.437e-5, 3.111e-8, -1.357e-11],
      'H2O': [ 0.00755, 1.411e-5, 1.442e-7, -4.567e-11],
      'O2':  [-0.00171, 9.682e-5, -2.571e-8, 4.312e-12],
      'N2':  [ 0.00312, 8.441e-5, -2.134e-8, 3.411e-12]
    }
    
    # Linear/molar average mixture rule is highly reliable for low-pressure flue gases
    λ = 0.0
    for gas, fraction in components.items():
      A, B, C, D = λ_coeff[gas]
      λ_gas = A + B*T_K + C*T_K**2 + D*T_K**3
      λ += fraction * λ_gas

    # Floor thermal conductivity to prevent negative values at high temperatures
    # (polynomial approximations can go negative outside their validity range)
    λ = np.maximum(λ, 1e-6)

    c_p = results['Cp']
    μ = results['μ']
    results['Pr'] = μ * c_p / λ

  return results[props[0]] if len(props) == 1 else [results[p] for p in props]

############################################################################################
def water_props(T=20, P=101325, props=['ρ', 'μ', 'λ', 'Cp', 'σ'], **kwargs):
  """
  Vectorized properties for liquid water at 1 atm (101325 Pa).
  Accuracy range: 10 - 100 °C.
  """
  T = np.asarray(T, dtype=float)
  P = np.asarray(P, dtype=float)
  results = {}

  if 'ρ' in props:
    # Density (Kell correlation, kg/m3)
    a = [999.83311, 0.0752, -0.0089, 7.36413e-5, -4.74639e-7, 1.34888e-9]
    results['ρ'] = (a[0] + a[1]*T + a[2]*T**2 + a[3]*T**3 + a[4]*T**4 + a[5]*T**5)

  if 'μ' in props:
    # Viscosity (Vogel-style correlation, Pa-s)
    T_K = T + 273.15
    results['μ'] = 0.001 * np.exp(-3.7188 + 578.919 / (T_K - 137.546))

  if 'λ' in props:
    # Thermal Conductivity (W/m-K)
    results['λ'] = 0.561 + 0.0019 * T - 8.0e-6 * T**2

  if 'Cp' in props:
    # Specific Heat Cp (J/kg-K)
    results['Cp'] = 4217.4 - 3.72 * T + 0.141 * T**2 - 0.00227 * T**3 + 1.28e-5 * T**4

  if 'σ' in props:
    # Surface Tension σ (N/m)
    # Derived from standard IAPWS data.
    results['σ'] = 0.07563 - 0.0001421 * T - 2.483e-7 * T**2 + 2.127e-9 * T**3 - 1.157e-11 * T**4

  if 'd' in props:
    # Liquid-phase diffusion coefficient of CO2 in water (Wilke-Chang), m²/s
    T_K = T + 273.15
    mu_cP = results['μ'] * 1000.0
    results['d'] = 7.4e-12 * (2.6 * 18.015)**0.5 * T_K / (mu_cP * 34.0**0.6)

  return results[props[0]] if len(props) == 1 else [results[p] for p in props]

############################################################################################
def temps_estimator(R_L__G, T_G_in, T_L_in, a_p, **kwargs):
    """
    Computes T_G_out and T_L_out across all operational regimes,
    including severe under-irrigation and dry bed edge cases.
    Also returns physically backed average temperatures (T_G_avg, T_L_avg)
    accounting for latent heat profiles.
    """
    T_G_in = np.asarray(T_G_in, dtype=float)
    T_L_in = np.asarray(T_L_in, dtype=float)
    R_L__G = np.asarray(R_L__G, dtype=float)
    a_p = np.asarray(a_p, dtype=float)

    # 1. Handle the absolute dry case (L/G -> 0) safely to avoid division by zero
    # If there is no liquid, gas goes straight through uncooled
    R_L__G_safe = np.where(R_L__G <= 1e-4, 1e-4, R_L__G)

    # 2. Define standard gas enthalpy (kJ/kg) tracking latent heat
    def calc_gas_enthalpy(T):
      # Polynomial fit of H_wet = c_p·T + x·H_vap(T), valid  for T = 0--90 ℃
      return 2.501 * T + 0.118 * T**2
        
    H_G_in = calc_gas_enthalpy(T_G_in)
    H_G_ideal_out = calc_gas_enthalpy(T_L_in) # Enthalpy of saturated gas if it perfectly pinched to the inlet liquid temperature

    # 3. Calculate NTU and Thermal Effectiveness (E)
    # As L/G drops, NTU drops, meaning the column loses its ability to cool the gas.
    # The constants below are scaled to provide a realistic decay curve for random packing.
    NTU = 0.8 * a_p * (R_L__G_safe**0.5) 
    Effectiveness = 1.0 - np.exp(-NTU)
    Effectiveness = np.where(R_L__G <= 1e-4, 0.0, Effectiveness) # Force effectiveness to 0 if there is physically no liquid flow

    # 4. Determine Actual Gas Outlet Enthalpy
    # E = (Actual Heat Spent) / (Maximum Possible Heat Spent)
    # H_G_in - H_G_out = Effectiveness * (H_G_in - H_G_ideal_out)
    H_G_out = H_G_in - Effectiveness * (H_G_in - H_G_ideal_out)

    # 5. Back-calculate T_G_out from its enthalpy polynomial
    # 0.118 * T^2 + 2.501 * T - H_G_out = 0
    a_coeff, b_coeff = 0.118, 2.501
    discriminant = b_coeff**2 - 4 * a_coeff * (-H_G_out)
    discriminant = np.clip(discriminant, 0.0, None) # Protect against numerical noise
    T_G_out = (-b_coeff + np.sqrt(discriminant)) / (2 * a_coeff)

    # 6. Global Energy Balance to find Water Outlet Temperature (Cp_water = 4.184 kJ/kg-K)
    delta_H_gas = H_G_in - H_G_out
    T_L_out = T_L_in + (delta_H_gas / (R_L__G_safe * 4.184))

    # 7. Final Thermodynamic Bounds Enforcement
    T_L_out = np.minimum(T_L_out, T_G_in - 0.1) # Water cannot physically exit hotter than the incoming gas
    T_G_out = np.maximum(T_G_out, T_L_in + 0.1) # Gas cannot exit colder than the incoming liquid
    T_G_out = np.where(R_L__G <= 1e-4, T_G_in, T_G_out)
    T_L_out = np.where(R_L__G <= 1e-4, T_G_in, T_L_out)

    # 8. Gas Phase Average (Log-Mean Enthalpy converted back to Temperature)
    delta_H = H_G_in - H_G_out
    delta_H_safe = np.where(delta_H == 0, 1e-6, delta_H) # Prevent division by zero if inlet equals outlet
    with np.errstate(divide='ignore', invalid='ignore'):
        H_G_avg = delta_H_safe / np.log(H_G_in / np.where(H_G_out <= 0, 1e-6, H_G_out))
    
    # Back-calculate T_G_avg from the average enthalpy
    disc_avg = b_coeff**2 - 4 * a_coeff * (-H_G_avg)
    disc_avg = np.clip(disc_avg, 0.0, None)
    T_G_avg = (-b_coeff + np.sqrt(disc_avg)) / (2 * a_coeff)

    # 9. Liquid Phase Average (True Logarithmic Heat Average)
    delta_T_L = T_L_out - T_L_in
    delta_T_L_safe = np.where(delta_T_L == 0, 1e-6, delta_T_L)
    with np.errstate(divide='ignore', invalid='ignore'):
        T_L_avg = delta_T_L_safe / np.log(T_L_out / np.where(T_L_in <= 0, 1e-6, T_L_in))
    
    # Fallback to simple average for absolute dry/zero-change edge cases
    T_G_avg = np.where(delta_H == 0, T_G_in, T_G_avg)
    T_L_avg = np.where(delta_T_L == 0, T_L_in, T_L_avg)

    return {'T_G_out':T_G_out, 'T_L_out':T_L_out, 'T_G_avg': T_G_avg, 'T_L_avg': T_L_avg}

############################################################################################
def liquid_holdup(R_L__G, D, D_p, phi_s, ε, U_s_G_in, ρ_G_avg, ρ_L_avg, μ_L_avg, G_cond, **kwargs):
  """
  Quick estimate of maximum possible condensate (perfect column, infinitely tall). No packing data needed.
  """
  # Defensive Conversion to NumPy Arrays
  R_L__G = np.asarray(R_L__G)
  D          = np.asarray(D)
  D_p        = np.asarray(D_p)
  phi_s      = np.asarray(phi_s)
  ε          = np.asarray(ε)
  U_s_G_in   = np.asarray(U_s_G_in)
  ρ_G_avg    = np.asarray(ρ_G_avg)
  ρ_L_avg    = np.asarray(ρ_L_avg)
  μ_L_avg    = np.asarray(μ_L_avg)
  G_cond     = np.asarray(G_cond)

  G_fg_in = U_s_G_in * ρ_G_avg * np.pi * D**2 / 4
  G_wtr_in = G_fg_in * R_L__G
  G_L = G_wtr_in + G_cond/2 # avg value

  U_s_L = G_L / ρ_L_avg / np.pi / D**2 * 4 # Superficial liquid (rinse water + condensate) velocity
  a_p = 6 * (1 - ε) / phi_s / D_p # specific surface area [m²/m³]
  Re_L = (ρ_L_avg * U_s_L * D_p) / (μ_L_avg * (1 - ε)) # Reynolds Number (Liquid)

  # Inertial regime (Re_L < Re_L_cr) https://doi.org/10.1016/j.cjche.2023.06.009 https://doi.org/10.1016/0950-4214(89)80016-7
  Fr_L = U_s_L**2 * a_p / 9.81 / ε**4.65 # liquid Froude number
  ε_L_inertial = 0.555 * Fr_L**0.333

  # Viscous regime (Re_L > Re_L_cr): Billet and Schultes equation https://doi.org/10.1205/026387699526520
  ε_L_viscous = (12 / 9.81 * μ_L_avg / ρ_L_avg * U_s_L * a_p**2)**0.333

  # Sigmoid Blend
  k = 0.2 # blending factor
  Re_L_cr = 60 # critical Reynolds
  exponent = np.clip(k * (Re_L - Re_L_cr), -100, 100) # Clip the exponent to prevent overflow
  w_v = 1 / (1 + np.exp(exponent))
  ε_L = (w_v * ε_L_viscous) + ((1 - w_v) * ε_L_inertial)

  return {
    'ε_L':ε_L,        # the fraction of total bed volume occupied by liquid, dimensionless
    'U_s_L_avg':U_s_L # average superficial velocity of liquid
  } # the fraction of total bed volume occupied by liquid, dimensionless

############################################################################################
def eff_surf_area(U_s_L_avg, D_p, a_p, ρ_L_avg, σ_L_avg, Re_L, **kwargs):
  """
  Estimates the effective interfacial area (a_eff) for random packings
  using the Onda et al. correlation.
  https://doi.org/10.1252/jcej.1.56
  """
  # 1. Defensive Conversion to NumPy Arrays
  U_s_L_avg  = np.asarray(U_s_L_avg, dtype=float)
  D_p        = np.asarray(D_p, dtype=float)
  a_p        = np.asarray(a_p, dtype=float)
  ρ_L_avg    = np.asarray(ρ_L_avg, dtype=float)
  σ_L_avg    = np.asarray(σ_L_avg, dtype=float) # Liquid surface tension [N/m or kg/s²]
  Re_L       = np.asarray(Re_L, dtype=float)

  σ_c = kwargs.get('σ_c', 0.061)  # critical surface tension, defaulting to 0.061 N/m for clean metal/ceramic particles.

  Re_L = Re_L / D_p * a_p # Reynolds (Re_L) scaled explicitly for Onda's wetting formula
  Fr_L = (U_s_L_avg**2 * a_p) / 9.81 # Froude (Fr_L) scaled for wetting
  We_L = (ρ_L_avg * U_s_L_avg**2) / (σ_L_avg * a_p) # Weber (We_L) accounts for surface tension forces

  # NaN-safe floors: non-finite dimensionless numbers collapse to the floor
  # instead of poisoning a_eff (creeping-flow / zero-flow edge cases)
  Re_L = np.where(np.isfinite(Re_L), np.maximum(Re_L, FLOOR_RE), FLOOR_RE)
  Fr_L = np.where(np.isfinite(Fr_L), np.maximum(Fr_L, FLOOR_FR), FLOOR_FR)
  We_L = np.where(np.isfinite(We_L), np.maximum(We_L, FLOOR_WE), FLOOR_WE)
  σ_L_avg = np.where(np.isfinite(σ_L_avg), np.maximum(σ_L_avg, 1e-6), 0.07)

  exponent = -1.45 * ((σ_c / σ_L_avg)**0.75) * (Re_L**0.1) * (Fr_L**-0.05) * (We_L**0.2)  # onda1968, eq. (1)
  exponent = np.clip(exponent, -300, 0)  # Clip exponent defensively to prevent exp() overflows at creeping flows
  ae_ap = 1.0 - np.exp(exponent)
  ae_ap = np.clip(ae_ap, 0.0, 1.0) # Physical Boundary Capping

  return ae_ap * a_p # Effective surface area

############################################################################################
def calculate_G_cond(χ_G_in_H2O, χ_G_in_CO2, χ_G_in_O2, U_s_G_in, T_G_in, T_L_in, D, P=101325, **kwargs):
  # Defensive Conversion to NumPy Arrays
  χ_G_in_H2O = np.asarray(χ_G_in_H2O)
  χ_G_in_CO2 = np.asarray(χ_G_in_CO2)
  χ_G_in_O2  = np.asarray(χ_G_in_O2)
  U_s_G_in   = np.asarray(U_s_G_in)
  T_G_in     = np.asarray(T_G_in)
  T_L_in     = np.asarray(T_L_in)
  D          = np.asarray(D)
  P          = np.asarray(P)

  # 1. Define species molar masses M
  M = {'H2O': 0.01802, 'CO2': 0.04401, 'O2': 0.03199, 'N2': 0.02801}
  χ_G_in_N2= 1.0 - χ_G_in_H2O - χ_G_in_CO2 - χ_G_in_O2

  # 2. Get Inlet Dry Gas Mass Flow
  ρ_G_in = gas_props(χ_CO2=χ_G_in_CO2, χ_H2O=χ_G_in_H2O, χ_O2=χ_G_in_O2, T=T_G_in, props=['ρ'])
  G_total_in = U_s_G_in * ρ_G_in * (np.pi * D**2 / 4)

  # Mass fraction of water in inlet
  Y_H2O_in = (χ_G_in_H2O * M['H2O']) / (
      χ_G_in_H2O*M['H2O'] + χ_G_in_CO2*M['CO2'] + χ_G_in_O2*M['O2'] + χ_G_in_N2*M['N2']
  )
  m_dry = G_total_in * (1 - Y_H2O_in) # Constant dry gas mass flow

  # 3. Calculate Inlet Humidity Ratio (omega_in)
  M_dry_in = (χ_G_in_CO2*M['CO2'] + χ_G_in_O2*M['O2'] + χ_G_in_N2*M['N2']) / (1 - χ_G_in_H2O)
  omega_in = (χ_G_in_H2O * M['H2O']) / ((1 - χ_G_in_H2O) * M_dry_in)

  # 4. Estimate Outlet Humidity Ratio (omega_out)
  # Assumption: Gas exits saturated (RH=100%) at water inlet temperature
  # P_sat from Antoine or similar
  P_sat_wtr = 10** (8.07131 - 1730.63 / (T_L_in + 233.426)) * 133.322 # Pa
  χ_star_G_out_H2O = P_sat_wtr / P

  # Note: Dry gas composition ratio (CO2/N2/O2) is assumed constant
  omega_out = (χ_star_G_out_H2O * M['H2O']) / ((1 - χ_star_G_out_H2O) * M_dry_in)

  # 5. Condensate Rate
  G_cond = m_dry * (omega_in - omega_out)
  return np.maximum(0, G_cond) # condensate output in kg/s. Condensation only if omega_in > omega_out

############################################################################################
def htu_m(k, α_e, U_s=None, flux=None, C=None):
  """
  Calculate mass Height of Transfer Unit.
   Supports two input modes:
    1. Kinematic mode: Provide U_s (Superficial velocity).
    2. Chemical flux mode: Provide flux (Molar flux) AND C (Molar concentration).

  flux is a molar flux [kmol/(m²·s)]
  C is a molar concentration [kmol/m³]
  U_s is a superficial velocity [m/s]
  k is a concentration-driven mass transfer coeff [m/s]
  α_e is an effective interfacial area [1/m]
  """

  if k is not None and α_e is not None:
    # Defensive Conversion to NumPy Arrays
    k   = np.asarray(k)
    α_e = np.asarray(α_e)
  else:
    return None

  if U_s is not None:
    U_s = np.asarray(U_s)
    return U_s / (k * α_e)
      
  elif flux is not None and C is not None:
    flux = np.asarray(flux)
    C   = np.asarray(C)
    return flux / (k * α_e * C)

############################################################################################
def output_gas_composition(χ_G_in_CO2, χ_G_in_H2O, χ_G_in_O2, R_L__G, U_s_G_in, T_G_in, T_L_in, D, L, P=101325, k_G=None, k_L=None, α_e=None, HTU_G=None, HTU_L=None, T_G_avg=None, **kwargs):
  """
  Calculate outlet gas composition after condensation using molar fluxes.
  Realistic prediction for a given packed height and mass transfer coefficients. Requires packing parameters.
  """
  # Convert to arrays
  χ_G_in_H2O = np.asarray(χ_G_in_H2O)
  χ_G_in_CO2 = np.asarray(χ_G_in_CO2)
  χ_G_in_O2  = np.asarray(χ_G_in_O2)
  R_L__G  = np.asarray(R_L__G)
  U_s_G_in = np.asarray(U_s_G_in)
  T_G_in   = np.asarray(T_G_in)
  T_wtr_in = np.asarray(T_L_in)
  D        = np.asarray(D)
  L        = np.asarray(L)
  P        = np.asarray(P)

  A = np.pi * D**2 / 4.0                     # cross-sectional area (m²)

  # ---------- 1. Inlet gas mass and molar flows ----------
  # Get gas density (kg/m³) and average molecular weight (kg/kmol)
  rho_G_in, M_G_in = gas_props(χ_H2O=χ_G_in_H2O, χ_CO2=χ_G_in_CO2, χ_O2=χ_G_in_O2, T=T_G_in, P=P, props=['ρ', 'M'])
  gas_mass_flow_in = U_s_G_in * rho_G_in * A          # kg/s
  G_total_in_kmol_s = gas_mass_flow_in / M_G_in      # kmol/s

  # Inert (dry gas) molar flow – constant
  G_inert_kmol_s = G_total_in_kmol_s * (1 - χ_G_in_H2O)   # kmol/s

  # ---------- 2. Inlet liquid molar flow from mass ratio ----------
  liquid_mass_flow_in = R_L__G * gas_mass_flow_in         # kg/s
  L_in_kmol_s = liquid_mass_flow_in / 0.01802           # kmol/s

  # ---------- 3. Equilibrium at water temperature ----------
  P_sat_mmHg = 10**(8.07131 - 1730.63 / (T_wtr_in + 233.426))
  P_sat = P_sat_mmHg * 133.322            # Pa
  χ_star_G_out_H2O = P_sat / P             # equilibrium mole fraction
  m = χ_star_G_out_H2O                     # slope of equilibrium line (x=1)

  rho_L_in = water_props(T=T_L_in, props=['ρ'])
  C_L = rho_L_in / 18.0152                 # liquid molar density (kmol/m³)
  R_gas = 8314.0                           # J/(kmol·K)

  # ---------- 4. Initial guess for outlet water mole fraction ----------
  χ_G_out_H2O = χ_star_G_out_H2O.copy()
  max_iter = 10

  for iteration in range(max_iter):
    # ----- 4a. Material balances -----
    G_total_out_kmol_s = G_inert_kmol_s / (1 - χ_G_out_H2O)
    delta_water = G_total_in_kmol_s * χ_G_in_H2O - G_total_out_kmol_s * χ_G_out_H2O
    L_out_kmol_s = L_in_kmol_s + delta_water

    # Average molar fluxes (kmol·m⁻²·s⁻¹)
    G_avg = (G_total_in_kmol_s + G_total_out_kmol_s) / (2 * A)
    L_avg = (L_in_kmol_s + L_out_kmol_s) / (2 * A)

    # ----- 4b. Average gas properties -----
    T_avg = T_G_avg if T_G_avg is not None else 0.7 * T_wtr_in + 0.3 * T_G_in
    C_total_avg = P / (R_gas * (T_avg + 273.15))   # total gas molar concentration (kmol/m³)

    # ----- 4c. HTU calculations (molar flux basis) -----
    HTU_G = htu_m(flux=G_avg, k=k_G, α_e=α_e, C=C_total_avg) if HTU_G is None else HTU_G
    HTU_L = htu_m(flux=L_avg, k=k_L, α_e=α_e, C=55.5) if HTU_L is None else HTU_L
    if HTU_G is None or HTU_L is None:
      return None

    stripping = m * G_avg / L_avg
    HTU_OG = HTU_G + stripping * HTU_L

    # ----- 4d. NTU and outlet mole fraction -----
    NTU_OG = L / HTU_OG
    χ_G_out_H2O_new = χ_star_G_out_H2O + (χ_G_in_H2O - χ_star_G_out_H2O) * np.exp(-NTU_OG)

    if np.all(np.abs(χ_G_out_H2O_new - χ_G_out_H2O) < 1e-8):
      χ_G_out_H2O = χ_G_out_H2O_new
      break
    χ_G_out_H2O = χ_G_out_H2O_new

  # ---------- 5. Final outputs ----------
  G_total_out_kmol_s = G_inert_kmol_s / (1 - χ_G_out_H2O)
  G_L_out = (G_total_in_kmol_s * χ_G_in_H2O - G_total_out_kmol_s * χ_G_out_H2O) * 18.02

  drχ_G_inert_avg_sum = 1 - χ_G_in_H2O
  χ_G_out_CO2 = χ_G_in_CO2 * drχ_G_inert_avg_sum / (1 - χ_G_out_H2O)
  χ_G_out_O2  = χ_G_in_O2  * drχ_G_inert_avg_sum / (1 - χ_G_out_H2O)
  M_G_out = gas_props(χ_H2O=χ_G_out_H2O, χ_CO2=χ_G_out_CO2, χ_O2=χ_G_out_O2, T=T_avg, P=P, props=['M'])

  # ------- 6. Log-mean averages ----------
  # 6.1. Calculate the Log-Mean for the H₂O phase (captures exponential condensation profile)
  Δχ_G_H2O = χ_G_in_H2O - χ_G_out_H2O
  Δχ_G_H2O_safe = np.where(Δχ_G_H2O == 0, 1e-6, Δχ_G_H2O)
  χ_G_out_H2O_safe = np.where(χ_G_out_H2O <= 1e-6, 1e-6, χ_G_out_H2O)
  χ_G_in_H2O_safe  = np.where(χ_G_in_H2O <= 1e-6, 1e-6, χ_G_in_H2O)
  with np.errstate(divide='ignore', invalid='ignore'):
      χ_G_avg_H2O = Δχ_G_H2O_safe / np.log(χ_G_in_H2O_safe / χ_G_out_H2O_safe)
  χ_G_avg_H2O = np.where(Δχ_G_H2O == 0, χ_G_in_H2O, χ_G_avg_H2O) # Handle zero-condensation dry edge case cleanly
  
  # 6.2. Pro-rate CO₂ and O₂ based on their average relative proportions 
  # to maintain strict closure (Sum of y = 1.0)
  remaining_space_avg = 1.0 - χ_G_avg_H2O
  ratio_CO2_in_dry = χ_G_in_CO2 / np.where((χ_G_in_CO2 + χ_G_in_O2) == 0, 1e-6, (χ_G_in_CO2 + χ_G_in_O2))
  ratio_CO2_out_dry = χ_G_out_CO2 / np.where((χ_G_out_CO2 + χ_G_out_O2) == 0, 1e-6, (χ_G_out_CO2 + χ_G_out_O2))
  ratio_CO2_avg_dry = (ratio_CO2_in_dry + ratio_CO2_out_dry) / 2.0
  
  χ_G_avg_CO2 = remaining_space_avg * ratio_CO2_avg_dry
  χ_G_avg_O2  = remaining_space_avg * (1.0 - ratio_CO2_avg_dry)

  # 6.3. Inert gas
  inert_bulk = 1.0 - χ_G_avg_H2O
  inert_interface = 1.0 - χ_star_G_out_H2O
  delta_inert = inert_bulk - inert_interface
  with np.errstate(divide='ignore', invalid='ignore'):
      χ_G_inert_avg = np.where(
          delta_inert == 0, 
          inert_bulk, 
          delta_inert / np.log(inert_bulk / np.where(inert_interface <= 1e-6, 1e-6, inert_interface))
      )


  # ------- 7. Superficial gas velocity ----------
  # 7.1. Calculate outlet gas density (kg/m³)
  rho_G_out = gas_props(χ_H2O=χ_G_out_H2O, χ_CO2=χ_G_out_CO2, χ_O2=χ_G_out_O2, T=T_avg, P=P, props=['ρ'])

  # 7.2. Calculate outlet superficial velocity (m/s)
  gas_mass_flow_out = G_total_out_kmol_s * M_G_out
  U_s_G_out = gas_mass_flow_out / (rho_G_out * A)

  # 7.3. Take the average of inlet and outlet velocities


  ### switch to LM?
  ### account for ε_eff???
  U_s_G_avg = (U_s_G_in + U_s_G_out) / 2.0


  return {
    'χ_G_out_H2O': χ_G_out_H2O,
    'χ_G_avg_H2O': χ_G_avg_H2O,
    'G_G_out': G_total_out_kmol_s * M_G_out, # gas output in kg/s
    'U_s_G_avg': U_s_G_avg,                   # superficial avg gas velocity in m/s
    'G_L_out': G_L_out,                       # condensate output in kg/s
    'χ_G_out_CO2': χ_G_out_CO2,
    'χ_G_out_O2': χ_G_out_O2,
    'χ_G_avg_CO2': χ_G_avg_CO2,
    'χ_G_avg_O2': χ_G_avg_O2,
    'C_G_avg': C_total_avg * 1000,           # avg molar density of gaseous phase, mol/m³
    'χ_G_inert_avg': χ_G_inert_avg,                # log-mean average mole fraction of the inert gas
    'G_inert_kmol_s': G_inert_kmol_s         # Molar flow rate of inert gas
  }

############################################################################################
def heat_transfer_coefficient(Nu, D_p, λ_G, **kwargs):
  """
  Calculate gas-phase heat transfer coefficient from Nusselt number.

  Nu = k_T_G * D_p / λ_G  →  k_T_G = Nu * λ_G / D_p

  Args:
    Nu: Nusselt number [-]
    D_p: Particle diameter [m]
    λ_G: Gas thermal conductivity [W/(m·K)]

  Returns:
    k_T_G: Heat transfer coefficient [W/(m²·K)]
  """
  Nu = np.asarray(Nu)
  D_p = np.asarray(D_p)
  λ_G = np.asarray(λ_G)

  k_T_G = Nu * λ_G / D_p
  return k_T_G

############################################################################################
def mass_transfer_coefficient(Sh, D_p, d_G, **kwargs):
  """
  Calculate gas-phase mass transfer coefficient from Sherwood number.

  Sh = k_G * D_p / d_G  →  k_G = Sh * d_G / D_p

  Args:
    Sh: Sherwood number [-]
    D_p: Particle diameter [m]
    d_G: Gas-phase diffusion coefficient [m²/s]

  Returns:
    k_G: Mass transfer coefficient [m/s]
  """
  Sh = np.asarray(Sh)
  D_p = np.asarray(D_p)
  d_G = np.asarray(d_G)

  k_G = Sh * d_G / D_p
  return k_G

############################################################################################
def mass_balance_flow_rates(G_G_in, G_L_in, G_cond, **kwargs):
  """
  Calculate outlet flow rates from mass balance.

  Mass balance:
  G_G_out = G_G_in - G_cond
  G_L_out = G_L_in + G_cond

  Args:
    G_G_in: Inlet gas mass flow rate [kg/s]
    G_L_in: Inlet liquid mass flow rate [kg/s]
    G_cond: Condensate rate [kg/s]

  Returns:
    dict with G_G_out, G_L_out [kg/s]
  """
  G_G_in = np.asarray(G_G_in)
  G_L_in = np.asarray(G_L_in)
  G_cond = np.asarray(G_cond)

  G_G_out = G_G_in - G_cond
  G_L_out = G_L_in + G_cond

  # Physical bounds
  G_G_out = np.maximum(G_G_out, 0.01 * G_G_in)
  G_L_out = np.maximum(G_L_out, G_L_in)

  return {
    'G_G_out': G_G_out,
    'G_L_out': G_L_out
  }

############################################################################################
def energy_balance_temperatures(
    k_T_G, a_eff, V_bed, ΔT_lm,
    G_cond, h_vap,
    G_G_in, G_L_in,
    Cp_G, Cp_L, **kwargs
):
  """
  Calculate outlet temperatures from energy balance.

  Energy balance:
  Q_sensible = k_T_G * a_eff * V_bed * ΔT_lm
  Q_latent = G_cond * h_vap
  Q_total = Q_sensible + Q_latent

  Gas energy balance:
  T_G_out = T_G_in - Q_total / (G_G_in * Cp_G)

  Liquid energy balance:
  T_L_out = T_L_in + Q_total / (G_L_in * Cp_L)

  Args:
    k_T_G: Gas-phase heat transfer coefficient [W/(m²·K)]
    a_eff: Effective interfacial area [m²/m³]
    V_bed: Packed bed volume [m³]
    ΔT_lm: Log-mean temperature difference [°C]
    G_cond: Condensate rate [kg/s]
    h_vap: Latent heat of vaporization [J/kg]
    G_G_in: Inlet gas mass flow rate [kg/s]
    G_L_in: Inlet liquid mass flow rate [kg/s]
    Cp_G: Gas specific heat [J/(kg·K)]
    Cp_L: Liquid specific heat [J/(kg·K)]

  Returns:
    dict with T_G_out, T_L_out [°C]
  """
  # Convert to arrays
  k_T_G = np.asarray(k_T_G)
  a_eff = np.asarray(a_eff)
  V_bed = np.asarray(V_bed)
  ΔT_lm = np.asarray(ΔT_lm)
  G_cond = np.asarray(G_cond)
  h_vap = np.asarray(h_vap)
  G_G_in = np.asarray(G_G_in)
  G_L_in = np.asarray(G_L_in)
  Cp_G = np.asarray(Cp_G)
  Cp_L = np.asarray(Cp_L)

  # Heat transfer rates
  Q_sensible = k_T_G * a_eff * V_bed * ΔT_lm
  Q_latent = G_cond * h_vap
  Q_total = Q_sensible + Q_latent

  # Outlet temperatures (direct calculation, no iteration needed)
  T_G_out = -Q_total / (G_G_in * Cp_G + 1e-10)
  T_L_out = Q_total / (G_L_in * Cp_L + 1e-10)

  return {
    'T_G_out': T_G_out,
    'T_L_out': T_L_out
  }

############################################################################################
class Interpolator:
  """
  Universal scattered-point interpolator for empirical table lookups.

  Supports two algorithms:
    - 'shepard': STD-normalized Inverse Distance Weighting (power p), with
        per-dimension box validity: free interpolation inside the tabulated
        span of every input dim, linear extrapolation up to value-based
        margins (multi-valued dims: [0.25*min, 1.25*max]; single-valued
        dims: constant over [0.9*v, 1.1*v]). NaN outside the box.
    - 'linear':  LinearND within the convex hull (barycentric interp), with
        capped one-step extrapolation beyond each hull vertex. NaN beyond cap.

  Supports optional cluster isolation: each cluster is treated as an independent
  scattered point set with its own hull / OOB boundary. Cross-cluster interpolation
  is NEVER allowed.

  Parameters
  ----------
  db : pd.DataFrame | (N, K) ndarray
      Source table. If DataFrame: columns resolved by name.
      If ndarray: columns referenced by index.
  input_cols : list of str (DataFrame) or int (ndarray)
      Which columns are interpolation inputs. REQUIRED — no lazy detection.
  output_cols : list of str (DataFrame) or int (ndarray)
      Which columns are interpolation outputs. REQUIRED.
  cluster_col : str, int, or None, default None
      Optional cluster-isolation column. None = single cloud.
  mode : {'shepard', 'linear'}, default 'shepard'
  p : float, default 2
      Shepard distance-weighting power. Shepard-only.
  eps_zero : float, default 1e-6
      Shepard distance floor to avoid division by zero. Shepard-only.
  buffer_factor : float, default 1.5
      Legacy radial OOB margin — kept as cluster sparsity metadata; shepard
      queries now use per-dim box validity instead.

  Raises
  ------
  ValueError
      If a requested column name is missing from a DataFrame.
      If input_cols and output_cols overlap.
      If Delaunay construction fails (mode='linear') due to geometric degeneracy.
  """

  # ---------- constructor & eager fit ----------
  def __init__(self, db, input_cols, output_cols, cluster_col=None,
               mode='shepard', p=2, eps_zero=1e-6, buffer_factor=1.5):
    if mode not in ('shepard', 'linear'):
      raise ValueError(f"Unknown mode '{mode}'. Use 'shepard' or 'linear'.")

    # Normalise cluster_col to always be a list (or None)
    if cluster_col is not None:
      if isinstance(cluster_col, (str, int, np.integer)):
        cluster_cols = [cluster_col]
      else:
        cluster_cols = list(cluster_col)
    else:
      cluster_cols = None

    # Resolve CSV path → DataFrame → ndarray
    if isinstance(db, str):
      try:
        import pandas as pd
      except ImportError:
        raise ImportError("pandas is required to load Interpolator from a CSV path string")
      import os
      if not os.path.isfile(db):
        raise FileNotFoundError(f"Interpolator: CSV not found at '{db}'")
      db = pd.read_csv(db)

    # Resolve DataFrame vs ndarray — column name validation happens here
    try:
      import pandas as pd
      is_df = isinstance(db, pd.DataFrame)
    except ImportError:
      is_df = False

    if is_df:
      missing = [c for c in input_cols if c not in db.columns]
      if missing:
        raise ValueError(
            f"Interpolator: input_cols {missing} not found in DataFrame. "
            f"Available: {list(db.columns)}")
      missing = [c for c in output_cols if c not in db.columns]
      if missing:
        raise ValueError(
            f"Interpolator: output_cols {missing} not found in DataFrame. "
            f"Available: {list(db.columns)}")
      if cluster_cols is not None:
        missing = [c for c in cluster_cols if c not in db.columns]
        if missing:
          raise ValueError(
              f"Interpolator: cluster_col(s) {missing} not found in DataFrame. "
              f"Available: {list(db.columns)}")

      overlap = set(input_cols) & set(output_cols)
      if overlap:
        raise ValueError(
            f"Interpolator: input_cols and output_cols overlap on columns {sorted(overlap)}")
      if cluster_cols is not None:
        overlap_ic = set(input_cols) & set(cluster_cols)
        if overlap_ic:
          raise ValueError(
              f"Interpolator: cluster_col and input_cols overlap on {sorted(overlap_ic)}")
        overlap_oc = set(output_cols) & set(cluster_cols)
        if overlap_oc:
          raise ValueError(
              f"Interpolator: cluster_col and output_cols overlap on {sorted(overlap_oc)}")

      X = db[list(input_cols)].to_numpy(dtype=float)
      Y = db[list(output_cols)].to_numpy(dtype=float)

      if cluster_cols is not None:
        # Build compound cluster key by joining stringified column values
        cluster_vals = db[cluster_cols].astype(str).agg('|'.join, axis=1).to_numpy()
      else:
        cluster_vals = None
    else:
      arr = np.asarray(db, dtype=float)
      if isinstance(input_cols, (int, np.integer)):
        input_cols = [int(input_cols)]
      if isinstance(output_cols, (int, np.integer)):
        output_cols = [int(output_cols)]

      input_cols = [int(c) for c in input_cols]
      output_cols = [int(c) for c in output_cols]

      overlap = set(input_cols) & set(output_cols)
      if overlap:
        raise ValueError(
            f"Interpolator: input_cols and output_cols overlap at indices {overlap}")

      if cluster_cols is not None:
        cluster_idx = [int(c) for c in cluster_cols]
        overlap_ic = set(input_cols) & set(cluster_idx)
        if overlap_ic:
          raise ValueError(
              f"Interpolator: cluster_col and input_cols overlap at indices {overlap_ic}")
        overlap_oc = set(output_cols) & set(cluster_idx)
        if overlap_oc:
          raise ValueError(
              f"Interpolator: cluster_col and output_cols overlap at indices {overlap_oc}")

        keep_input = [c for c in input_cols if c not in cluster_idx]
        keep_output = [c for c in output_cols if c not in cluster_idx]
        X = arr[:, keep_input] if keep_input else np.empty((arr.shape[0], 0))
        Y = arr[:, keep_output] if keep_output else np.empty((arr.shape[0], 0))
        if len(cluster_idx) == 1:
          cluster_vals = arr[:, cluster_idx[0]].astype(str)
        else:
          cluster_vals = arr[:, cluster_idx].astype(str)
          cluster_vals = np.array(['|'.join(row) for row in cluster_vals])
      else:
        cluster_vals = None
        X = arr[:, input_cols]
        Y = arr[:, output_cols]

    self.mode = mode
    self.p = p
    self.eps_zero = eps_zero
    self.buffer_factor = buffer_factor
    self.n_out = Y.shape[1]
    self.n_in = X.shape[1]
    self._cluster_radius = 0.10   # hypersphere radius for tiny clusters (n=1)
    self._seg_extrap_pct = 0.10  # 10% extrapolation beyond segment endpoints (n=2 linear)

    # Global (full-dataset) scales — used for tiny clusters where per-cluster
    # std is meaningless (n=1 → std=0 → scales=1.0 = raw space, which is wrong).
    if len(X) > 0:
      self._global_scales = np.std(X, axis=0)
      self._global_scales = np.where(self._global_scales == 0, 1.0, self._global_scales)
    else:
      self._global_scales = np.ones(X.shape[1])

    # ---- Build per-cluster metadata ----
    if cluster_vals is None:
      self.clusters = [self._build_cluster(X, Y, np.arange(len(X)), mode)]
    else:
      labels = np.asarray(cluster_vals)
      unique_labels = np.unique(labels)
      self.clusters = []
      for lbl in unique_labels:
        mask = labels == lbl
        self.clusters.append(
          self._build_cluster(X, Y, np.where(mask)[0], mode))

  # ---------- per-cluster construction ----------
  def _build_cluster(self, X, Y, idx, mode):
    """Build all precomputed metadata for a single cluster."""
    Xc = X[idx]
    Yc = Y[idx]
    n = len(Xc)
    d = Xc.shape[1] if n > 0 else 0

    meta = {'X': Xc, 'Y': Yc, 'idx': idx, 'n': n, 'd': d}

    # STD normalization factors
    #   n=0/1 → use GLOBAL scales (per-cluster std is meaningless)
    #   n≥2  → use per-cluster std
    if n <= 1:
      scales = self._global_scales.copy()
    elif n > 1:
      scales = np.std(Xc, axis=0)
      scales = np.where(scales == 0, self._global_scales, scales)
    else:
      scales = np.ones(d)
    meta['scales'] = scales
    meta['X_norm'] = Xc / scales if n > 0 else Xc

    # Per-dimension box validity + linear extrapolation slopes:
    #   >= 2 distinct values in dim k -> box [0.25*min, 1.25*max]
    #   single value v               -> box [0.9*v, 1.1*v], slope 0
    span_lo, span_hi, box_lo, box_hi, slopes = self._box_and_slopes(Xc, Yc)
    meta['span_lo'] = span_lo
    meta['span_hi'] = span_hi
    meta['box_lo'] = box_lo
    meta['box_hi'] = box_hi
    meta['slopes'] = slopes

    # ── Tiny-cluster special cases (n=1, n=2 linear) ──────────────────
    if n == 1:
      meta['is_tiny'] = True
      meta['tiny_kind'] = 'single'
      # Hypersphere OOB radius in normalized space (10% of a std dev)
      meta['max_dist'] = self._cluster_radius
      meta['seg_dir'] = None
      meta['seg_len'] = None
      meta['seg_y'] = None
      meta['tri'] = None
      meta['hull_vertices'] = None
      meta['hull_steps'] = None
      meta['lnd_list'] = None
      return meta

    if n == 2 and mode == 'linear' and d >= 2:
      meta['is_tiny'] = True
      meta['tiny_kind'] = 'segment'
      # Build segment: direction, length, endpoint values
      dx = meta['X_norm'][1] - meta['X_norm'][0]
      seg_len = np.linalg.norm(dx)
      if seg_len < self.eps_zero:
        # Two coincident points → treat as single point
        meta['tiny_kind'] = 'single'
        meta['max_dist'] = self._cluster_radius
        meta['seg_dir'] = None
        meta['seg_len'] = None
        meta['seg_y'] = None
      else:
        meta['seg_dir'] = dx / seg_len
        meta['seg_len'] = seg_len
        # Pre-store endpoint Y values for fast line interp
        meta['seg_y'] = np.column_stack([Yc[0], Yc[1]])  # (n_out, 2)
      meta['tri'] = None
      meta['hull_vertices'] = None
      meta['hull_steps'] = None
      meta['lnd_list'] = None
      return meta

    meta['is_tiny'] = False

    # ── Normal-sized clusters (n≥3 linear, any n≥2 shepard) ──────────
    if mode == 'shepard':
      # OOB: max nearest-neighbor gap across all points
      dm = squareform(pdist(meta['X_norm'], metric='euclidean'))
      np.fill_diagonal(dm, np.nan)
      max_native_gap = np.nanmax(np.nanmin(dm, axis=1))
      meta['max_dist'] = max_native_gap * self.buffer_factor

    elif mode == 'linear':
      tri, hull_inds, hull_steps, lnd_list = \
        self._build_linear_metadata(Xc, Yc)
      meta['tri'] = tri
      meta['hull_vertices'] = hull_inds
      meta['hull_steps'] = hull_steps
      meta['lnd_list'] = lnd_list

    return meta

  def _build_linear_metadata(self, Xc, Yc):
    """Build Delaunay, per-output LinearNDInterpolators, and per-hull-vertex step sizes."""
    n, d = Xc.shape
    if n < d + 1:
      return None, None, None, None

    try:
      tri = Delaunay(Xc)
    except Exception as e:
      raise ValueError(
        f"Interpolator(mode='linear'): Delaunay triangulation failed — "
        f"your input points are geometrically degenerate (exactly colinear/"
        f"coplanar or have zero variance in some column). "
        f"Check that every input column actually varies within this cluster, "
        f"or switch to mode='shepard'.") from e

    # Build one LinearNDInterpolator per output column (skip NaN per-col)
    lnd_list = []
    for col_idx in range(Yc.shape[1]):
      y_vals = Yc[:, col_idx]
      valid = ~np.isnan(y_vals)
      if np.sum(valid) >= d + 1:
        try:
          lnd = LinearNDInterpolator(Xc[valid], y_vals[valid], fill_value=np.nan)
        except Exception:
          lnd = None
      else:
        lnd = None
      lnd_list.append(lnd)

    hull_inds = np.unique(tri.convex_hull.ravel())

    if len(Xc) > 1:
      all_d = cdist(Xc, Xc)
      np.fill_diagonal(all_d, np.inf)
      hull_steps = np.array([np.min(all_d[v]) for v in hull_inds])
    else:
      hull_steps = np.array([1.0])

    return tri, hull_inds, hull_steps, lnd_list

  # ---------- box validity & extrapolation slopes ----------
  def _box_and_slopes(self, Xc, Yc):
    """Per-dim box bounds and linear extrapolation slopes.

    Multi-valued dims get box [0.25*min, 1.25*max]; single-valued dims get
    constant box [0.9*v, 1.1*v].  Slopes are marginal trends between the
    extreme tabulated values of each dim (group means, NaN-aware); dims
    without a usable trend get slope 0 (constant extension).
    """
    n, d = Xc.shape
    n_out = Yc.shape[1]
    span_lo = Xc.min(axis=0)
    span_hi = Xc.max(axis=0)
    multi = span_hi > span_lo
    box_lo = np.where(multi, 0.25 * span_lo, 0.9 * span_lo)
    box_hi = np.where(multi, 1.25 * span_hi, 1.1 * span_hi)
    slopes = np.zeros((n_out, d))
    for k in range(d):
      if not multi[k]:
        continue
      lo_rows = Yc[Xc[:, k] == span_lo[k]]
      hi_rows = Yc[Xc[:, k] == span_hi[k]]
      for c in range(n_out):
        lo_vals = lo_rows[:, c]
        hi_vals = hi_rows[:, c]
        lo_vals = lo_vals[~np.isnan(lo_vals)]
        hi_vals = hi_vals[~np.isnan(hi_vals)]
        if len(lo_vals) == 0 or len(hi_vals) == 0:
          continue
        slopes[c, k] = (hi_vals.mean() - lo_vals.mean()) / (span_hi[k] - span_lo[k])
    return span_lo, span_hi, box_lo, box_hi, slopes

  # ---------- call ----------
  def __call__(self, *args):
    X_query = np.column_stack([np.asarray(a, dtype=float).ravel() for a in args])

    results = []
    for cluster in self.clusters:
      results.append(self._query_cluster(cluster, X_query))

    # For each query row, pick the nearest cluster that returns a valid
    # (non-NaN) result. NaN if all clusters say NaN.
    n_rows = X_query.shape[0]
    out = np.full((n_rows, self.n_out), np.nan)

    # For each cluster, compute "which queries does it cover"
    # A query belongs to the nearest cluster with a valid result for it
    all_nn_dists = []
    for cluster, vals in zip(self.clusters, results):
      if cluster['n'] == 0:
        all_nn_dists.append(np.full(n_rows, np.inf))
        continue
      d = cdist(X_query, cluster['X'])   # RAW space — same units for fair cluster comparison
      all_nn_dists.append(np.min(d, axis=1))

    all_nn_dists = np.array(all_nn_dists)           # (n_clusters, n_rows)
    # Winner = nearest cluster whose result for the row is valid (non-NaN);
    # a nearby out-of-box cluster cannot shadow a farther in-box one.
    valid_mask = np.array([~np.all(np.isnan(r), axis=1) for r in results])
    winner = np.argmin(np.where(valid_mask, all_nn_dists, np.inf), axis=0)

    for row_i in range(n_rows):
      winner_cl = self.clusters[winner[row_i]]
      winner_vals = results[winner[row_i]]
      # If nearest-cluster distance is ∞ → no cluster has points → NaN
      if np.isinf(all_nn_dists[winner[row_i], row_i]):
        continue
      out[row_i] = winner_vals[row_i]

    if self.n_out == 1:
      return out[:, 0]
    return tuple(out[:, j] for j in range(self.n_out))

  # ---------- single-cluster query ----------
  def _query_cluster(self, cluster, X_query):
    """Interpolate all output columns for a single cluster."""
    n_rows = X_query.shape[0]

    if cluster.get('is_tiny'):
      return self._query_tiny(cluster, X_query)

    Xc = cluster['X']
    Yc = cluster['Y']

    if self.mode == 'shepard':
      return self._query_shepard(cluster, X_query)
    else:
      return self._query_linear(cluster, X_query, Xc, Yc)

  # ---------- tiny-cluster query (n=1 single point, n=2 line segment) ───────
  def _query_tiny(self, cluster, X_query):
    """Handle OOB-bounded interpolation for tiny clusters.

    n=1  → per-dim box [0.9*v, 1.1*v]. Within box: constant.
           Outside: NaN. Works in both shepard and linear modes.
    n=2  (linear, d≥2) → line-segment interpolation. t ∈ [-0.1, 1.1] valid,
           else NaN. Falls back to nearest-neighbor for n=2 shepard or
           n=2 linear+d<2.
    """
    n_rows = X_query.shape[0]
    n_out = self.n_out
    Xc = cluster['X']
    Yc = cluster['Y']
    scales = cluster['scales']

    if cluster['n'] == 0:
      return np.full((n_rows, n_out), np.nan)

    Xq_norm = X_query / scales
    Xc_norm = cluster['X_norm']

    if cluster['tiny_kind'] == 'single':
      # Per-dim box OOB: constant value over [0.9*v, 1.1*v] per input dim
      in_bounds = np.all((X_query >= cluster['box_lo']) &
                         (X_query <= cluster['box_hi']), axis=1)
      out = np.full((n_rows, n_out), np.nan)
      for col_idx in range(n_out):
        v = Yc[0, col_idx]
        if not np.isnan(v):
          out[in_bounds, col_idx] = v
      return out

    if cluster['tiny_kind'] == 'segment':
      # Line-segment projection + t ∈ [-seg_extrap_pct, 1+seg_extrap_pct]
      seg_dir = cluster['seg_dir']
      seg_len = cluster['seg_len']
      seg_y = cluster['seg_y']  # (n_out, 2)
      # Project query onto line: t = dot(q - p0, dir) / seg_len
      q_minus_p0 = Xq_norm - Xc_norm[0]
      t = q_minus_p0 @ seg_dir / seg_len   # (n_rows,)
      # Perpendicular distance (for safety — OOB if far off the line)
      proj = Xc_norm[0] + t[:, np.newaxis] * seg_dir[np.newaxis, :] * seg_len
      perp_dist = np.linalg.norm(Xq_norm - proj, axis=1)
      # Max perpendicular distance we tolerate: 10% of segment length
      perp_max = seg_len * self._seg_extrap_pct

      out = np.full((n_rows, n_out), np.nan)
      valid_t = (t >= -self._seg_extrap_pct) & (t <= 1.0 + self._seg_extrap_pct)
      valid_perp = perp_dist <= perp_max
      valid = valid_t & valid_perp
      # Linear interp: y = y0 + t * (y1 - y0)
      t_clamped = np.clip(t, 0.0, 1.0)
      for col_idx in range(n_out):
        y0 = seg_y[col_idx, 0]
        y1 = seg_y[col_idx, 1]
        if not (np.isnan(y0) and np.isnan(y1)):
          out[valid, col_idx] = y0 + t_clamped[valid] * (y1 - y0)
      return out

    # Fallback (n=2 shepard, or n=2 linear d<2): box-guarded IDW
    return self._query_shepard(cluster, X_query)

  def _query_shepard(self, cluster, X_query):
    """Box-guarded IDW.

    Valid iff the query lies inside the per-dim box in EVERY input dim
    (multi-valued dims: [0.25*min, 1.25*max]; single-valued: [0.9*v, 1.1*v]).
    Inside the tabulated span the standard IDW blend is used; outside the
    span but inside the box, the IDW estimate (evaluated at the clamped
    query) is linearly extrapolated along the out-of-span dims using the
    precomputed marginal slopes. Outside the box → NaN.
    """
    X_query = np.asarray(X_query, dtype=float)
    n_rows = X_query.shape[0]

    # Axis-aligned box validity: inside the box in EVERY input dim
    in_box = np.all((X_query >= cluster['box_lo']) &
                    (X_query <= cluster['box_hi']), axis=1)

    # Clamp to the tabulated span: IDW weights are evaluated inside the span;
    # the clamping offset per dim is the extrapolation distance.
    Xq_c = np.clip(X_query, cluster['span_lo'], cluster['span_hi'])
    Xq_c_norm = Xq_c / cluster['scales']
    dists = np.linalg.norm(
        Xq_c_norm[:, np.newaxis, :] - cluster['X_norm'][np.newaxis, :, :], axis=2)
    delta = X_query - Xq_c                    # (n_rows, d) extrapolation offsets

    out = np.full((n_rows, self.n_out), np.nan)
    for col_idx in range(self.n_out):
      y_vals = cluster['Y'][:, col_idx]
      valid = ~np.isnan(y_vals)
      if not np.any(valid):
        continue
      dv = dists[:, valid]
      yv = y_vals[valid]
      w = 1.0 / (np.maximum(dv, self.eps_zero) ** self.p)
      y_interp = np.sum(w * yv, axis=1) / np.sum(w, axis=1)
      # Linear extrapolation along out-of-span dims
      y_interp = y_interp + delta @ cluster['slopes'][col_idx]
      # Non-negativity guard — extrapolation can flip coefficient signs
      # (e.g. stichlmair C3 goes negative at σ_p=30 mN/m); physics forbids it.
      y_interp = np.maximum(y_interp, 0.0)
      y_interp[~in_box] = np.nan
      out[:, col_idx] = y_interp
    return out

  def _query_linear(self, cluster, X_query, Xc, Yc):
    n_rows = X_query.shape[0]
    n_out = self.n_out
    out = np.full((n_rows, n_out), np.nan)

    n_cl = cluster['n']
    tri = cluster['tri']
    hull_inds = cluster['hull_vertices']
    hull_steps = cluster['hull_steps']
    lnd_list = cluster['lnd_list']

    d = Xc.shape[1] if n_cl > 0 else 0

    # Special cases
    if n_cl == 0:
      return out
    # n_cl == 1/2 are dispatched to _query_tiny by _query_cluster — dead here

    if tri is None:
      # Insufficient points for D-Dim Delaunay → nearest-neighbor fallback
      nn_inds = np.argmin(cdist(X_query, Xc), axis=1)
      for row_i in range(n_rows):
        out[row_i] = Yc[nn_inds[row_i]]
      return out

    # --- Step 1: scipy LinearND for each output column ---
    for col_idx, lnd in enumerate(lnd_list):
      if lnd is None:
        continue
      out[:, col_idx] = lnd(X_query)

    # --- Step 2: One-step extrapolation for rows still NaN in ALL columns ---
    # A row needs extrapolation only if every output column is NaN (query was outside hull)
    all_nan_mask = np.all(np.isnan(out), axis=1)
    if not np.any(all_nan_mask):
      return out

    outside_rows = np.where(all_nan_mask)[0]
    hull_pts = Xc[hull_inds]
    hull_dist = cdist(X_query[outside_rows], hull_pts)
    nearest_hull = np.argmin(hull_dist, axis=1)
    hull_dist_min = hull_dist[np.arange(hull_dist.shape[0]), nearest_hull]

    for local_i, row_i in enumerate(outside_rows):
      v = nearest_hull[local_i]
      dist = hull_dist_min[local_i]
      step = hull_steps[v]

      if dist > step + 1e-10:
        continue  # beyond one step → NaN (already set)

      # Vertex's nearest cluster point (for slope estimation)
      all_d = cdist([Xc[hull_inds[v]]], Xc)[0]
      all_d[all_d == 0] = np.inf
      nn_idx = np.argmin(all_d)
      nn_step = all_d[nn_idx]

      if nn_step < 1e-12:
        continue  # duplicate vertex → skip

      for col_idx in range(n_out):
        y_v = Yc[hull_inds[v], col_idx]
        y_nn = Yc[nn_idx, col_idx]
        if np.isnan(y_v) or np.isnan(y_nn):
          continue
        grad = (y_nn - y_v) / nn_step
        out[row_i, col_idx] = y_v + grad * dist

    return out