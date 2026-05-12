import numpy as np
from dm_control import suite
from dm_control import viewer

print("--- Visi robotai: ---")
for domain_name, task_name in suite.ALL_TASKS:
    print(f"Robotas: {domain_name:<15} | Užduotis: {task_name}")
print()

env = suite.load(domain_name="humanoid", task_name="stand", task_kwargs={'time_limit': float('inf')})

print("--- Roboto varikliai: ---")
motor_count = env.action_spec().shape[0]
for i in range(motor_count):
    motor_name = env.physics.model.id2name(i, 'actuator')
    print(f"{i}: {motor_name}")
print()

def controller(time_step):
    # Išjungti motorai
    return np.ones(motor_count)

    # Visi motorai įjungiami atsitiktine galia
    # return np.random.uniform(low=-1, high=1, size=motor_count)

    # Natūralesnės atsitiktinės reikšmės
    # return np.clip(np.random.normal(loc=0.0, scale=0.3, size=motor_count), -1.0, 1.0)

viewer.launch(env, policy=controller)
