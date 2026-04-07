"""
simulator.py
Simulates network failures and evaluates Shamir's Secret Sharing threshold reachability.
"""
import random
import networkx as nx
from typing import List, Dict, Tuple
from shamir_mpc import ShamirSecretSharing

class MPCSimulator:
    """
    Simulates Fault-Tolerant MPC by assigning shares to network nodes and 
    testing resilience against random and targeted node failures.
    """
    def __init__(self, graph: nx.Graph, secret: int, threshold: int):
        self.original_graph = graph.copy()
        self.threshold = threshold
        self.secret = secret
        self.n_nodes = len(graph.nodes)
        self.sss = ShamirSecretSharing()
        self._distribute_shares()

    def _distribute_shares(self):
        """Distributes cryptographic shares as node attributes."""
        shares = self.sss.generate_shares(self.secret, self.n_nodes, self.threshold)
        for i, node in enumerate(self.original_graph.nodes()):
            self.original_graph.nodes[node]['share'] = shares[i]

    def simulate_attack(self, fraction_removed: float, attack_type: str = 'random') -> bool:
        """
        Removes a fraction of nodes based on the attack type.
        Returns True if any remaining connected component can reconstruct the secret.
        """
        G = self.original_graph.copy()
        num_to_remove = int(self.n_nodes * fraction_removed)

        if num_to_remove >= self.n_nodes:
            return False

        if attack_type == 'random':
            nodes_to_remove = random.sample(list(G.nodes()), num_to_remove)
        elif attack_type == 'targeted':
            # Target nodes with the highest betweenness centrality (network bottlenecks)
            centrality = nx.betweenness_centrality(G)
            sorted_nodes = sorted(centrality.items(), key=lambda item: item[1], reverse=True)
            nodes_to_remove = [node for node, cent in sorted_nodes[:num_to_remove]]
        else:
            raise ValueError("attack_type must be 'random' or 'targeted'")

        G.remove_nodes_from(nodes_to_remove)

        # Check if any remaining connected component has >= threshold nodes
        # and physically verify the cryptographic reconstruction
        for component in nx.connected_components(G):
            if len(component) >= self.threshold:
                # Cryptographic verification
                component_shares = [G.nodes[n]['share'] for n in list(component)[:self.threshold]]
                reconstructed = self.sss.reconstruct_secret(component_shares)
                if reconstructed == self.secret:
                    return True
        return False