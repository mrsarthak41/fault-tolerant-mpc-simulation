# Simulating Fault-Tolerant MPC over Complex Networks

## Overview
This repository contains a Python-based simulation engine evaluating the fault tolerance of **Multi-Party Computation (MPC)** protocols under diverse network topologies. Specifically, it implements **Shamir's Secret Sharing (SSS)** and measures the probability of successful secret reconstruction against both stochastic node failures and targeted adversarial attacks.

## Mathematical Intuition
Shamir's Secret Sharing relies on polynomial interpolation over a finite Galois Field $\mathbb{F}_p$. To share a secret $S$ with threshold $t$ among $n$ parties, a polynomial of degree $t-1$ is constructed:

$$f(x) = S + a_1 x + a_2 x^2 + \dots + a_{t-1} x^{t-1} \pmod p$$

Each node $i$ receives a unique share $(x_i, y_i) = (i, f(i) \pmod p)$. 

Reconstruction is achieved via Lagrange interpolation. If a connected component of the network retains at least $t$ nodes, they can collaboratively reconstruct the secret $S = f(0)$ using the Lagrange basis polynomials:

$$S = \sum_{j=1}^{t} y_j \prod_{m \neq j} \frac{x_m}{x_m - x_j} \pmod p$$

## Graph Theoretic Approach
A cryptographic threshold protocol is only as robust as the underlying communication network. This simulation maps $n$ shares to nodes across three canonical network paradigms:
1. **Erdős-Rényi (Random):** Represents unorganized, decentralized meshes.
2. **Barabási-Albert (Scale-Free):** Represents hub-and-spoke models (e.g., the Internet), characterized by preferential attachment.
3. **Watts-Strogatz (Small-World):** Represents highly clustered networks with short average path lengths (e.g., social trust networks).

**Adversary Models:**
* *Random Failure:* Nodes drop offline uniformly at random.
* *Targeted Attack:* An adversary systematically isolates network segments by removing nodes with the highest **Betweenness Centrality**, effectively severing critical communication bridges required to pool $t$ shares.

## System Requirements & Setup
* Python 3.8+
* `networkx`
* `numpy`, `pandas`
* `matplotlib`, `seaborn`

To run this in **Jupyter Lab**:
1. Ensure the dependencies are installed: `pip install networkx numpy pandas matplotlib seaborn`
2. Place `shamir_mpc.py`, `network_topology.py`, `simulator.py`, and `analyze.py` in the same directory.
3. Open a new notebook in that directory and run:

```python
%matplotlib inline
from analyze import run_experiment, plot_results

# Run a localized simulation
df_results = run_experiment(n_nodes=100, threshold=25, trials=20)
plot_results(df_results)