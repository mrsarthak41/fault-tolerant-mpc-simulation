"""
network_topology.py
Generates various network topologies using NetworkX.
"""
import networkx as nx

class NetworkGenerator:
    """
    Encapsulates the generation of distinct network topologies for MPC simulation.
    """
    @staticmethod
    def generate_erdos_renyi(n: int, p: float, seed: int = None) -> nx.Graph:
        """Generates a random graph (Binomial/Erdős-Rényi model)."""
        return nx.erdos_renyi_graph(n, p, seed=seed)

    @staticmethod
    def generate_barabasi_albert(n: int, m: int, seed: int = None) -> nx.Graph:
        """Generates a scale-free graph using preferential attachment."""
        return nx.barabasi_albert_graph(n, m, seed=seed)

    @staticmethod
    def generate_watts_strogatz(n: int, k: int, p: float, seed: int = None) -> nx.Graph:
        """Generates a small-world graph."""
        return nx.watts_strogatz_graph(n, k, p, seed=seed)