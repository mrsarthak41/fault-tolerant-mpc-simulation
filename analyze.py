"""
analyze.py
Executes the simulation suite and visualizes cryptographic resilience metrics.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from network_topology import NetworkGenerator
from simulator import MPCSimulator

def run_experiment(n_nodes: int = 100, threshold: int = 30, trials: int = 20):
    """Runs the simulation across all topologies and attack types."""
    removal_fractions = np.linspace(0.0, 0.8, 17) # From 0% to 80% removal
    results = []
    secret = 42894729  # Arbitrary test secret

    for trial in range(trials):
        # Generate Graphs
        topologies = {
            'Erdős-Rényi (Random)': NetworkGenerator.generate_erdos_renyi(n_nodes, 0.1),
            'Barabási-Albert (Hubs)': NetworkGenerator.generate_barabasi_albert(n_nodes, 3),
            'Watts-Strogatz (Small-World)': NetworkGenerator.generate_watts_strogatz(n_nodes, 6, 0.1)
        }

        for topo_name, G in topologies.items():
            # Random Attack Simulation
            sim_random = MPCSimulator(G, secret, threshold)
            # Targeted Attack Simulation
            sim_targeted = MPCSimulator(G, secret, threshold)

            for frac in removal_fractions:
                success_rand = sim_random.simulate_attack(frac, attack_type='random')
                success_targ = sim_targeted.simulate_attack(frac, attack_type='targeted')

                results.append({'Topology': topo_name, 'Attack': 'Random Failure', 
                                'Fraction Removed': frac, 'Success': int(success_rand)})
                results.append({'Topology': topo_name, 'Attack': 'Targeted Attack', 
                                'Fraction Removed': frac, 'Success': int(success_targ)})

    df = pd.DataFrame(results)
    # Average the success over trials to get the Success Rate
    summary_df = df.groupby(['Topology', 'Attack', 'Fraction Removed']).mean().reset_index()
    return summary_df

def plot_results(df: pd.DataFrame):
    """Generates comparative plots using Seaborn."""
    sns.set_theme(style="whitegrid", context="paper", font_scale=1.2)
    
    g = sns.relplot(
        data=df, x="Fraction Removed", y="Success", 
        hue="Topology", col="Attack", kind="line", 
        linewidth=2.5, marker="o", height=5, aspect=1.2
    )
    
    g.set_axis_labels("Fraction of Nodes Removed", "Reconstruction Success Rate")
    g.set_titles("{col_name}")
    g.fig.suptitle("Fault-Tolerant MPC (Shamir's SSS): Topological Resilience", y=1.05, weight='bold')
    
    plt.tight_layout()
    plt.show()

# Execution entry point for Jupyter Notebook
if __name__ == "__main__":
    print("Running simulations. This may take a moment depending on the number of trials...")
    df_results = run_experiment(n_nodes=100, threshold=20, trials=30)
    plot_results(df_results)