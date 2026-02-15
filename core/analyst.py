import networkx as nx
import matplotlib.pyplot as plt
import io
from typing import List, Dict, Any

class NeuralAnalyst:
    """
    Advanced Cognitive Analytics for Agentic AI Threat Mapping.
    """
    
    def __init__(self):
        self.revenue_per_hour = 2000.0 # Average scammer revenue in INR
        
    def build_syndicate_graph(self, log_data: List[Dict[str, Any]]) -> Any:
        """
        Constructs a NetworkX graph with High-Fidelity 'Linear' aesthetics.
        - Glowing Nodes
        - Cyberpunk Edges
        - Dark Mode Optimized
        """
        G = nx.Graph()
        
        # Parse logs
        for log in log_data:
            if log.get("event") == "PHANTOM_DEPLOYED":
                target = log.get("target", "UNKNOWN")
                scammer_id = log.get("session", "UNK")[-4:]
                scammer_node = f"T-{scammer_id}" # T for Threat
                
                # Semantic Roles
                G.add_node(target, color='#ef4444', type='victim', size=300, label=target[:15]) 
                G.add_node(scammer_node, color='#ffffff', type='actor', size=150, label=scammer_node)
                
                G.add_edge(target, scammer_node)
        
        if G.number_of_nodes() == 0:
            return None
            
        # 1. LAYOUT ENGINE
        try:
            pos = nx.kamada_kawai_layout(G)
        except:
            pos = nx.spring_layout(G, k=0.8, seed=42)

        # 2. PLOT SETUP
        plt.style.use('dark_background')
        fig, ax = plt.subplots(figsize=(12, 7))
        fig.patch.set_alpha(0.0)
        ax.patch.set_alpha(0.0)
        
        # 3. DRAW EDGES
        nx.draw_networkx_edges(G, pos, ax=ax, alpha=0.2, edge_color='#71717a', width=3.0)
        nx.draw_networkx_edges(G, pos, ax=ax, alpha=0.6, edge_color='#52525b', width=1.0)
        
        # 4. DRAW NODES
        node_colors = [G.nodes[n]['color'] for n in G.nodes()]
        node_sizes_glow = [G.nodes[n]['size'] * 6 for n in G.nodes()]
        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors, node_size=node_sizes_glow, alpha=0.15, linewidths=0)
        
        node_sizes_core = [G.nodes[n]['size'] for n in G.nodes()]
        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors, node_size=node_sizes_core, alpha=0.9, linewidths=0)
        
        # 5. LABELS
        labels = {n: G.nodes[n].get('label', n) for n in G.nodes()}
        nx.draw_networkx_labels(G, pos, ax=ax, labels=labels, font_size=8, font_color='#e4e4e7', font_family='monospace', font_weight='bold')
        
        ax.axis('off')
        plt.tight_layout()
        
        return fig

    def get_network_stats(self, log_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Returns statistical metrics about the threat network.
        """
        G = nx.Graph()
        for log in log_data:
            if log.get("event") == "PHANTOM_DEPLOYED":
                target = log.get("target", "UNKNOWN")
                scammer_id = log.get("session", "UNK")[-4:]
                G.add_edge(target, f"T-{scammer_id}")
                
        if G.number_of_nodes() == 0:
            return {"nodes": 0, "edges": 0, "density": 0, "suspects": 0}
            
        return {
            "nodes": G.number_of_nodes(),
            "edges": G.number_of_edges(),
            "density": nx.density(G),
            "suspects": len([n for n in G.nodes() if n.startswith("T-")])
        }

    def calculate_economic_damage(self, session_count: int, avg_duration_min: int = 5) -> str:
        """
        Calculates potential revenue denied to the syndicate.
        """
        total_hours = (session_count * avg_duration_min) / 60.0
        damage = total_hours * self.revenue_per_hour
        return f"₹{damage:,.2f}"
