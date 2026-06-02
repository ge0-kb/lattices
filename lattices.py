# Provided by ChatGPT

from sage.all import *

class EvenLattice:
    """
    Integral lattice given by a Gram matrix.
    """

    def __init__(self, gram):
        self.G = Matrix(ZZ, gram)

        if self.G.nrows() != self.G.ncols():
            raise ValueError("Gram matrix must be square")

        self.rank = self.G.nrows()

    def determinant(self):
        return self.G.det()

    def signature(self):
        return self.G.signature()

    def dual_lattice_matrix(self):
        return self.G.inverse()

    def smith_form(self):
        return self.G.smith_form()

    def discriminant_group(self):
        D,U,V = self.G.smith_form()
        return [D[i,i] for i in range(D.nrows()) if D[i,i] > 1]

    def direct_sum(self, other):
        return EvenLattice(block_diagonal_matrix(
            self.G,
            other.G
        ))

    def orthogonal_complement(self, vectors):
        V = Matrix(ZZ, vectors)
        return V * self.G

    def __repr__(self):
        return f"EvenLattice(rank={self.rank}, det={self.determinant()})"