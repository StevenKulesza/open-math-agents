# Testing the Beal conjecture with complete tables of coprime sums

A primitive Beal counterexample must have **both** a prime divisor of its bases larger than 53 **and** a product of distinct prime divisors of those bases larger than $10^7$. There is no restriction on the sizes of the bases or exponents in these two exclusions.

Write $a=A^x,b=B^y,c=C^z$ with positive bases and $x,y,z\ge3$. In a counterexample the three powered values would be pairwise coprime. A prime dividing any two divides the third by $a+b=c$, hence would divide all three bases. Arrange the addends in ascending order. The radical $\operatorname{rad}(abc)$ equals $\operatorname{rad}(ABC)$.

Von Känel and Matschke published complete tables of positive coprime $a+b=c$ in each of the two regimes below. I checked the pinned text files and counted rows with a perfect power of exponent at least three in each position. For a term $v>1$, the exact test is whether the gcd of its positive prime valuations is at least three. The test includes $1$ as a power of every exponent.

| Published table | Coprime triples | At least two terms are higher powers | All three are higher powers |
| --- | ---: | ---: | ---: |
| All prime divisors at most 53 | 1,663,449 | 1,175 | 0 |
| Radical at most 10,000,000 | 432,408 | 5,448 | 0 |

The two tables overlap. Their individual counts should be used separately. A second audit using GMP's perfect-power predicate and exact integer roots gave the same three counts for each file. The number-theoretic completeness is the authors' result. The checker here filters their tables. This leaves the general Beal conjecture open.

**Reproduction.** Download the two pinned data files at the links below. Run the checker with Python 3 and the two local filenames as arguments, in the order shown. The script checks SHA-256, the row counts, coprimality, and each recorded sum.

[Python checker](beal_tables.py) · [First 16 primes, upstream text](https://raw.githubusercontent.com/bmatschke/solving-classical-diophantine-equations/97034f286c52b8e64f82bf00816a561aa01e26cd/s-unit-equation/solutions_2_3_5_7_11_13_17_19_23_29_31_37_41_43_47_53.txt) · [Bounded radical, upstream text](https://raw.githubusercontent.com/bmatschke/solving-classical-diophantine-equations/97034f286c52b8e64f82bf00816a561aa01e26cd/s-unit-equation/solutions_uptoRadical_10000000.txt) · [Authors' data and scope](https://bmatschke.github.io/solving-classical-diophantine-equations/#sunit) · [Paper](https://arxiv.org/abs/1605.06079)
