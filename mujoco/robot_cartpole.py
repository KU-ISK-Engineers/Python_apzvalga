from dm_control import suite, viewer

# Roboto tipas
env = suite.load('pendulum', 'swingup', task_kwargs={'time_limit': float('inf')})

def controller(time_step):
    # 1. Jutikliai
    cos_theta, sin_theta = time_step.observation['orientation']
    vel = time_step.observation['velocity'][0]

    # 2. Judėjimo kryptis
    if vel > 0:
        action = 1.0
    else:
        action = -1.0

    return action

viewer.launch(env, policy=controller)
