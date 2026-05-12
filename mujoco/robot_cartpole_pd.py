import numpy as np
from dm_control import suite, viewer

# Roboto tipas
env = suite.load('pendulum', 'swingup', task_kwargs={'time_limit': float('inf')})

# PD valdiklio koeficientai
KP = 0.01
KD = 0.06

def controller(time_step):
    # 1. Jutikliai
    cos_theta, sin_theta = time_step.observation['orientation']
    vel = time_step.observation['velocity'][0]

    # 2. Judėjimo kryptis
    if vel > 0:
        action = 1.0
    else:
        action = -1.0

    # 3. Paklaida tarp būsimos ir norimos padėties: aukštis + greitis
    error = (1 + cos_theta) + (vel * np.sign(action))

    # 4. PD valdiklis
    # P koeficientas: Galia pagal aukščio skirtumą
    # D koeficientas: Galia pagal greitį
    p_term = KP * error
    d_term = KD * vel

    # Galutinė PD valdiklio judėjimo galia
    pd_correction = (p_term + d_term) * np.sign(action)

    # Galutinė judėjimo galia (judėjimą slopina PD valdiklis)
    final_action = action - (pd_correction * np.sign(action))

    # Galutinė reikšmė įtalpinama į [-1, 1] intervalą
    final_action = np.clip(final_action, -1.0, 1.0)

    return final_action

viewer.launch(env, policy=controller)
