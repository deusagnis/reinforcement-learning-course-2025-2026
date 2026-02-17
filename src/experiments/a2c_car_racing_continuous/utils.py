import numpy as np

def compute_gae(rewards, values, next_values, masks, gamma=0.99, lam=0.95):
    advantages = np.zeros_like(rewards)
    gae = 0

    for t in reversed(range(len(rewards))):
        if t == len(rewards) - 1:
            next_value = next_values[-1]
        else:
            next_value = values[t + 1]

        delta = rewards[t] + gamma * next_value * masks[t] - values[t]
        gae = delta + gamma * lam * masks[t] * gae
        advantages[t] = gae

    returns = advantages + values
    return advantages, returns