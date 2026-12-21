# Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree

Given a weighted undirected graph, return the indices of its critical edges and pseudo-critical edges across all minimum spanning trees.

The solution compares the minimum spanning tree cost when each edge is excluded or forced, using Kruskal's algorithm and Union-Find.
