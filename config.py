"""Dry packed-bed pressure-drop configuration: 6 inputs, one ΔP output."""
import os

import numpy as np

REPORTS_DIR = 'reports'
REPORT_IMAGES_DIR = os.path.join(REPORTS_DIR, 'report_images')
REPORT_LINK_PREFIX = '../'
REPORT_IMAGES_PREFIX = 'report_images/'
EXP_DATA_DIR = 'exp_data'
NN_MODELS_DIR = 'models'

P_ATM = 101_325.0
T_REF = 298.15                    # K (25 °C)
RHO_REF = 1.177                   # kg/m³, 50% RH air at 25 °C, 1 atm
MU_REF = 1.823e-5                 # Pa·s
DRY_LIQUID_TEMP_C = 25.0
DRY_SURFACE_TENSION = 0.055       # N/m; legacy wet-correlation argument only
COMPRESSIBILITY_ENABLED = True
AIR_EQUIVALENCE_TOL = 0.05        # per-row admission gate for resolved rho_G/mu_G
# Reference-air admission band for each resolved row (25 °C reference).
T_REF_ADMISSION_TOL = 10.0        # °C

# D is sampled directly. L and Dp are sampled as ratios to D and expanded
# immediately; absolute manufacturability bounds are applied separately.
input_params = [
    {'name': 'D', 'logScaling': False, 'type': 'independent',
     'range': (0.05, 5.0), 'units': 'm', 'desc': 'Packing equivalent diameter'},
    {'name': 'L', 'logScaling': True, 'type': 'dependent', 'base': 'D',
     'ratio_range': (1.0, 100.0), 'units': 'm', 'desc': 'Packing length'},
    {'name': 'D_p', 'logScaling': True, 'type': 'dependent', 'base': 'D',
     'ratio_range': (1.0 / 500.0, 1.0 / 1.5), 'units': 'm',
     'desc': 'Particle volume-equivalent diameter'},
    {'name': 'phi_s', 'logScaling': False, 'type': 'independent',
     'range': (0.5, 1.0), 'units': None, 'desc': 'Particle sphericity'},
    {'name': 'ε', 'logScaling': False, 'type': 'independent',
     'range': (0.36, 0.70), 'units': None, 'desc': 'Dry bed void fraction'},
    {'name': 'U_s_G_in', 'logScaling': True, 'type': 'independent',
     'range': (0.01, 5.0), 'units': 'm/s',
     'desc': 'Superficial gas velocity at reference conditions'},
]
INPUT_ALIASES = {'U_s': 'U_s_G_in', 'U_s_G': 'U_s_G_in', 'eps': 'ε',
                 'epsilon': 'ε', 'phi': 'phi_s'}

GEOMETRIC_BOUNDS = {
    'D': (0.05, 5.0),
    'L': (0.1, 10.0),
    'D_p': (0.002, 0.050),
}

essential_params = [
    {'name': 'ΔP', 'units': 'Pa', 'desc': 'Pressure drop',
     'e1': 0.30, 'e2': 1.00},
]
derived_params = []
output_params = essential_params + derived_params
PHYSICS_OUTPUT = {'pressure': 'ΔP'}

# Reproducibility floors are 1σ. Log parameters use max(0.01*x, floor).
SIGMA_INPUT_FLOOR_LINEAR_1SIGMA = {'D': 5.0e-4, 'phi_s': 0.02, 'ε': 0.01}
SIGMA_INPUT_FLOOR_LOG_1SIGMA = {'L': 0.001, 'D_p': 0.0005, 'U_s_G_in': 0.01}
SIGMA_OUTPUT_FLOOR_1SIGMA = {'ΔP': 5.0}
SIGMA_REPRO_REL_FLOW = 0.01
SIGMA_CONSISTENCY_INLET_FLOW = float(np.sqrt(2.0) * SIGMA_REPRO_REL_FLOW)

SOBOL_EXPONENT = int(os.environ.get('FRAMEWORK_SOBOL_EXPONENT', 12))
SOBOL_SEED = 20260928

# Incremental refinement (`run.py --refine`). Stability is assessed on the
# cumulative considered population and on identical old Sobol rows.
REFINE_MAX_M = 25
REFINE_PATIENCE = 2
REFINE_SHARE_TV = 0.02
REFINE_A_COVERAGE_PP = 0.1  # percentage points
REFINE_BLIND_RATE_DELTA = 0.001
REFINE_OLD_PRED_REL = 0.05
# Sampling-precision gate: upper95 minus the observed blind rate. Allowed
# half-width is max(absolute floor, relative * blind_rate), where
# 0.0005 = 0.05 percentage points and 0.01 = 1% relative precision.
REFINE_BLIND_CI_HALFWIDTH = 0.0005
REFINE_BLIND_CI_RELATIVE = 0.01
REFINE_GAP_JACCARD = 0.90
N_WORKERS = int(os.environ.get(
    'FRAMEWORK_N_WORKERS', str(min(4, os.cpu_count() or 1))))
CHECKPOINT_WALL_SECONDS = int(os.environ.get('FRAMEWORK_CHECKPOINT_WALL_SECONDS', 600))
CHECKPOINT_SCHEMA = 'dry-pressure-v2'

HARD_CONSTRAINTS_ENABLED = True
HARD_DP_TOL_PA = 0.1
SOFT_CONSTRAINTS_ENABLED = False
FLOOR_RE = 1e-3
FLOOR_FR = 1e-6
FLOOR_WE = 1e-6

VALIDITY_THRESHOLD = 0.5

# v_exp prior for models without scored experimental evidence: the median of
# the scored models when data cover at least V_EXP_PRIOR_MIN_COVERAGE of the
# design space, else UNVALIDATED_V_EXP. Coverage = share of equal-population
# cells (V_EXP_COVERAGE_BINS per input over the considered design space)
# holding at least one data row; insensitive to row clustering.
UNVALIDATED_V_EXP = 0.5
V_EXP_PRIOR_MIN_COVERAGE = 0.2
V_EXP_COVERAGE_BINS = 3

N_MIN_SAMPLES_A = 40
N_MIN_NEIGHBORS_A = 40
A_RULE_RHO_0 = 0.5
A_RULE_C_TAU = 1.0

S_MIN_FLOORS = {'ΔP': 5.0}
SAFETY_FLOORS = {
    'L': 1e-4, 'D_p': 1e-7, 'D': 1e-4,
    'ε': (0.05, 0.98), 'ε_eff': (0.05, 0.98), 'ε_L': (0.0, 0.9),
    'phi_s': (0.5, 1.0), 'σ_p': 1e-4, 'a_p': 1.0, 'a_eff': 1.0,
    'A_cross': 1e-6, 'ρ_G_avg': 1e-6, 'μ_G_avg': 1e-9,
    'U_s_G_avg': 1e-9, 'Re_G': 1e-6, 'Re_m': 1e-6,
    'ρ_L_avg': 1.0, 'μ_L_avg': 1e-6, 'U_s_L_avg': 0.0,
    'P_in': 1e3, 'T_G_in': 0.0,
}

K_MIN_BALLTREE = 0.03
K_MIN_STRICT = 0.05
SUPPORT_K_OVERRIDE = None
SUPPORT_K_MAX_INFLATE = 1.25
V_EXP_SPLIT = 0.5
V_EXP_NOISE_Z = 2.0
R2_DEFAULT_SYNTH = 0.85

NN_HIDDEN = (64, 64)
NN_EPOCHS = 1000
NN_PATIENCE = 60
NN_LR = 1e-3
# 0: no L2 regularisation. Validation error tracks training error closely, so
# decay is not needed; a nonzero value slows the mean-scale losses noticeably.
NN_WEIGHT_DECAY = 0.0
NN_BATCH = 128
NN_EMB_DIM = 4
LAMBDA_R_INIT = 1.0
LAMBDA_R_FACTOR = 1.5
FACILITY_RMS_TARGET = (0.1, 0.2)
# Residual decay: every design row is a zero-correction target whose weight
# falls to zero near the experimental data. One band per input; relative
# (log-ratio) for RESIDUAL_DECAY_RELATIVE inputs, absolute for the others.
# The total zero-target weight is RESIDUAL_ZERO_FAR_WEIGHT x the measured
# weight; it does not scale with the mean closeness of the design space.
RESIDUAL_DECAY_BAND = {'D': 0.05, 'L': 0.05, 'D_p': 0.05, 'U_s_G_in': 0.025,
                       'phi_s': 0.10, 'ε': 0.05}
RESIDUAL_DECAY_RELATIVE = ('D', 'L', 'D_p', 'U_s_G_in')
RESIDUAL_ZERO_FAR_WEIGHT = 1.0
VALIDITY_SIGMOID_SCALE = 0.05
VALIDITY_P_CLIP = (0.02, 0.98)
# Served-gate cut on the validity field. The trained field is bimodal with a
# gap near 0.6: points with p >= 0.6 are ~99% champion-valid, points below are
# <=2% valid, so 0.6 gives precision-first flagging (recall ~0.98).
GATE_THRESHOLD = 0.6
NN_RELMED_ALARM = 0.30
NN_GEN_GAP_ALARM = 0.50
NN_BOOTSTRAP_B = 200
MODEL_DIAG_FLOOR_RATIO_ALARM = 1.5
MODEL_DIAG_FLOOR_RATIO_FAIL = 2.5
MODEL_DIAG_MIN_SPLIT_N = 50
MODEL_DIAG_BATCH_TOL = 1e-4
MODEL_DIAG_ENVELOPE_FACTOR = 10.0
MODEL_DIAG_FLOOR_MIN_N = 20

# All top-level implementations present in the adopted source file. Being
# registered means evaluated, not endorsed: original validity masks still
# decide whether a model claims a point.
_MODEL_CONTEXTS = {
    'stichlmair1989': ['Re_G', 'L', 'ε_L'],
    #'mackowiak1990': ['Re_G', 'Re_L', 'L'],
    #'billet1999': ['Re_G', 'Re_L', 'R_L__G', 'L'],
    'carman1937': ['Re_G', 'L', 'D'], 'morcom1946': ['Re_G', 'L'],
    'ergun1952': ['Re_G', 'L'], 'kurten1966': ['Re_G', 'L'],
    'handly1968': ['Re_G', 'L'], 'tallmadge1970': ['Re_G', 'L'],
    'reichelt1972': ['Re_G', 'L', 'D'], 'macdonald1979': ['Re_G', 'L'],
    'foscolo1983': ['Re_G', 'L'], 'fahien1983': ['Re_G', 'L', 'D'],
    'meyer1985': ['Re_G', 'L'], 'paterson1986': ['Re_G', 'L', 'D'],
    'watanabe1989': ['Re_G', 'L'], 'comiti1989': ['Re_G', 'L', 'D'],
    'fand1990': ['Re_G', 'L', 'D'], 'lee1994': ['Re_G', 'L'],
    'liu1994': ['Re_G', 'L', 'D'], 'avontuur1996': ['Re_G', 'L'],
    'oneill1997': ['Re_G', 'L', 'D'], 'eisfeld2001': ['Re_G', 'L', 'D'],
    'nemec2005': ['Re_G', 'L'], 'montillet2007': ['Re_G', 'L', 'D'],
    'cheng2011': ['Re_G', 'L', 'D'], 'harrison2013': ['Re_G', 'L', 'D'],
    'seckendorff2020': ['Re_G', 'L'], 'reger2023': ['Re_G', 'L'],
    'dixon2023': ['Re_G', 'L', 'D'],
}
_MODEL_NAMES = [
    'stichlmair1989', 'carman1937',
    'morcom1946', 'rose1949', 'ergun1952', 'wentz1963', 'kurten1966',
    'mehta1969', 'hicks1970', 'tallmadge1970', 'reichelt1972',
    'kuo1978', 'macdonald1979', 'kta1981', 'jones1983', 'foscolo1983',
    'fahien1983', 'meyer1985', 'paterson1986', 'watanabe1989',
    'comiti1989', 'fand1990', 'foumeny1993', 'lee1994', 'liu1994',
    'avontuur1996', 'oneill1997', 'hayes1995', 'critoph1996',
    'raichura1999', 'eisfeld2001', 'yu2002',
    'felice2004', 'nemec2005', 'montillet2007', 'carpinlioglu2008',
    'ozahi2008', 'cheng2011', 'harrison2013', 'erdim2015', 'guo2017',
    'seckendorff2020', 'cheng2021', 'reger2023', 'dixon2023', 'wu2025',
    'xu2026', 'leva1949', 'handly1968',
]
# Preserve source order and any accidental historical duplicate names.
_MODEL_NAMES = list(dict.fromkeys(_MODEL_NAMES))
src_models = [
    {'name': name, 'physics': 'pressure', 'native_holdup': True,
     'native_wet': True, 'inContext': _MODEL_CONTEXTS.get(name, ['Re_G', 'L'])}
    for name in _MODEL_NAMES
]

a_rules = [
    {
        'name': 'Laminar Stress Test', 'abbrev': 'LST', 'y': 'ΔP',
        'input': lambda dm, **kw: dm['U_s_G_avg'] * dm['μ_G_avg'] / dm['D_p'] ** 2,
        'output': lambda dm, y: y / dm['L'], 'expected_corr': 'pos',
        'affects': ['ΔP'], 'control_param': 'Re_m',
        'control_range': (None, 1000), 'context': ['Re_G', 'L'],
        'equation': r'$\Delta P/L \propto \mu_G U_s/D_p^2$',
    },
    {
        'name': 'Turbulent Stress Test', 'abbrev': 'TST', 'y': 'ΔP',
        'input': lambda dm, **kw: dm['U_s_G_avg'] ** 2 * dm['ρ_G_avg'] / dm['D_p'],
        'output': lambda dm, y: y / dm['L'], 'expected_corr': 'pos',
        'affects': ['ΔP'], 'control_param': 'Re_m',
        'control_range': (10, None), 'context': ['Re_G', 'L'],
        'equation': r'$\Delta P/L \propto \rho_G U_s^2/D_p$',
    },
]
gate_desc = {
    'G1': 'Model error', 'G2': 'Too few valid points (<40)',
    'G3': 'No matching output', 'G4': 'Context mismatch',
    'G5': 'Model failure', 'G6': 'Validity check failed',
}
