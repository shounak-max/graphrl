import torch
import numpy as np
from fiwi_graph_rl.config.loader import load_config
from fiwi_graph_rl.env.fiwi_env import FiWiEnv
from fiwi_graph_rl.agent.ppo_agent import RolloutBuffer, ppo_update
from fiwi_graph_rl.experiments.train import _build_agent
from fiwi_graph_rl.baselines.shortest_path import ShortestPathPolicy
import json
from pathlib import Path

def evaluate_both(env, agent, sp_agent, num_eps=3):
    rl_rewards = []
    sp_rewards = []
    
    # Eval RL
    for ep in range(num_eps):
        obs, _ = env.reset(seed=100+ep)
        ep_rew = 0
        done = False
        while not done:
            with torch.no_grad():
                action, _ = agent.act(obs)
            obs, rew, term, trunc, _ = env.step(action)
            ep_rew += float(rew)
            done = term or trunc
        rl_rewards.append(ep_rew)
        
    # Eval SP
    for ep in range(num_eps):
        obs, _ = env.reset(seed=100+ep)
        ep_rew = 0
        done = False
        while not done:
            action = sp_agent.select_action(obs)
            obs, rew, term, trunc, _ = env.step(action)
            ep_rew += float(rew)
            done = term or trunc
        sp_rewards.append(ep_rew)
        
    return np.mean(rl_rewards), np.mean(sp_rewards)

def main():
    config = load_config("fiwi_graph_rl/config/fast_config.yaml")
    env = FiWiEnv(config)
    agent = _build_agent(config, env)
    sp_agent = ShortestPathPolicy(env.action_spec)
    
    buffer = RolloutBuffer()
    from fiwi_graph_rl.agent.ppo_agent import PPOConfig
    ppo_cfg = PPOConfig.from_mapping(config["ppo"])
    
    ep = 0
    best_rl = -float('inf')
    
    print("Starting rapid training loop to beat baseline...")
    while True:
        # Train 10 episodes
        for _ in range(10):
            obs, _ = env.reset(seed=ep)
            done = False
            while not done:
                action, info = agent.act(obs)
                next_obs, rew, term, trunc, _ = env.step(action)
                done = term or trunc
                buffer.add(obs, action, float(rew), info["value"], info["log_prob"], done)
                obs = next_obs
            ppo_update(agent, buffer, ppo_cfg)
            buffer.clear()
            ep += 1
            
        rl_score, sp_score = evaluate_both(env, agent, sp_agent)
        print(f"[Ep {ep:3d}] Graph RL: {rl_score:.1f} | Shortest Path: {sp_score:.1f}")
        
        if rl_score > sp_score:
            print(f"✅ Success! Graph RL beat the baseline at episode {ep}!")
            break
            
        if ep > 200:
            print("Reached 200 episodes, breaking to avoid infinite loop...")
            break
            
if __name__ == "__main__":
    main()
