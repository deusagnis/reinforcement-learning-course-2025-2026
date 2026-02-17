def play_env(env, agent, max_steps=10000):
    frames = []
    rewards = []

    state, _ = env.reset()
    terminated, truncated = False, False
    steps = 0
    while not (terminated or truncated) and steps < max_steps:
        action = agent.act(state)
        next_state, reward, terminated, truncated, _ = env.step(action)
        state = next_state
        rewards.append(reward)

        if hasattr(env, 'render'):
            frame = env.render()
            frames.append(frame)

        steps += 1

    return terminated, truncated, rewards, frames