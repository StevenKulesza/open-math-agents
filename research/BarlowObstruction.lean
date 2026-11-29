import Lean

/-!
# A036559: the conjectured exclusions are genuine

This file proves one implication of the Barlow packing distance conjecture
of Conway and Sloane (https://oeis.org/A036559). It runs in Lean 4.33.1
with core alone. The converse is open in this work.

The predicate occurs uses horizontal coordinates in a triangular layer of
basis length √3 and angle 60 degrees. The squared layer spacing is 2.
At a different registry add (e₁+e₂)/3 to the horizontal displacement.
A separation of one layer forces a different registry, and a separation of
zero forces the same registry. Both are possible at larger separations.

Tripling either squared-length formula gives x²+xy+y²+6h². The norm has
restricted residues modulo 3, 4 and 9. Divisibility of the ternary form by
four forces all three coordinates even. Descent then disposes of every
power-of-four family. The last finite checks use the layer restrictions.
-/

namespace Barlow

def norm (x y : Int) : Int := x*x + x*y + y*y

private theorem residues (x y z : Fin 16) :
    (norm (x.val : Int) y.val + 6*(z.val : Int)*z.val) % 16 ≠ 14 := by
  revert x y z
  decide

theorem excludes_residue (x y z : Int) :
    (norm x y + 6*z*z) % 16 ≠ 14 := by
  let i : Fin 16 := ⟨(x%16).toNat, by omega⟩
  let j : Fin 16 := ⟨(y%16).toNat, by omega⟩
  let k : Fin 16 := ⟨(z%16).toNat, by omega⟩
  have hi : (i.val : Int) = x%16 := by dsimp [i]; omega
  have hj : (j.val : Int) = y%16 := by dsimp [j]; omega
  have hk : (k.val : Int) = z%16 := by dsimp [k]; omega
  have h := residues i j k
  rw [hi,hj,hk] at h
  intro bad
  apply h
  unfold norm at *
  simpa only [Int.add_emod, Int.mul_emod, Int.emod_emod] using bad

private theorem even_residues (i j k : Fin 4) :
    (norm (i.val : Int) j.val + 6*(k.val : Int)*k.val) % 4 = 0 →
    i.val % 2 = 0 ∧ j.val % 2 = 0 ∧ k.val % 2 = 0 := by
  revert i j k
  decide

private theorem descend {x y z m : Int} (h : norm x y + 6*z*z = 4*m) :
    norm (x/2) (y/2) + 6*(z/2)*(z/2) = m := by
  let i : Fin 4 := ⟨(x%4).toNat, by omega⟩
  let j : Fin 4 := ⟨(y%4).toNat, by omega⟩
  let k : Fin 4 := ⟨(z%4).toNat, by omega⟩
  have h0 : (norm x y + 6*z*z) % 4 = 0 := by omega
  have e := even_residues i j k
  have ci : (i.val : Int) = x%4 := by dsimp [i]; omega
  have cj : (j.val : Int) = y%4 := by dsimp [j]; omega
  have ck : (k.val : Int) = z%4 := by dsimp [k]; omega
  rw [ci,cj,ck] at e
  have he := e (by unfold norm at *; simpa only [Int.add_emod, Int.mul_emod, Int.emod_emod] using h0)
  have hx : x = 2*(x/2) := by omega
  have hy : y = 2*(y/2) := by omega
  have hz : z = 2*(z/2) := by omega
  rw [hx,hy,hz] at h
  unfold norm at *
  grind

theorem excluded_family (e : Nat) (k x y z : Int) :
    norm x y + 6*z*z ≠ 3*(4:Int)^e*(16*k+10) := by
  induction e generalizing x y z with
  | zero =>
    have h := excludes_residue x y z
    simp
    first | omega | grind
  | succ e ih =>
    intro he
    have he' : norm x y + 6*z*z = 4*(3*4^e*(16*k+10)) := by
      rw [Int.pow_succ] at he
      grind
    exact ih (x/2) (y/2) (z/2) (descend he')

def occurs (n : Nat) : Prop :=
  ∃ (h : Nat) (u v : Int),
    (h ≠ 1 ∧ (n : Int) = 2 * (h : Int)^2 + 3 * (u^2 + u*v + v^2)) ∨
    (0 < h ∧ (n : Int) = 2 * (h : Int)^2 + 3 * (u^2 + u*v + v^2) + 3 * (u+v) + 1)


theorem missing_squared_distance (e k : Nat) :
    ¬ occurs (4^e * (16*k+10)) := by
  rintro ⟨h,u,v,hs | hd⟩
  · have a := hs.2
    have b := excluded_family e (k : Int) (3*u) (3*v) (h : Int)
    simp only [Int.natCast_mul, Int.natCast_add, Int.natCast_pow, Int.cast_ofNat_Int] at a
    apply b
    unfold norm
    grind
  · have a := hd.2
    have b := excluded_family e (k : Int) (3*u+1) (3*v+1) (h : Int)
    simp only [Int.natCast_mul, Int.natCast_add, Int.natCast_pow, Int.cast_ofNat_Int] at a
    apply b
    unfold norm
    grind

private theorem not_six (x y : Int) : norm x y % 9 ≠ 6 := by
  have small (i j : Fin 9) : norm (i.val : Int) j.val % 9 ≠ 6 := by
    revert i j
    decide
  let i : Fin 9 := ⟨(x%9).toNat, by omega⟩
  let j : Fin 9 := ⟨(y%9).toNat, by omega⟩
  have h := small i j
  have ci : (i.val : Int) = x%9 := by dsimp [i]; omega
  have cj : (j.val : Int) = y%9 := by dsimp [j]; omega
  rw [ci,cj] at h
  intro ha
  apply h
  unfold norm at *
  simpa only [Int.add_emod, Int.mul_emod, Int.emod_emod] using ha

private theorem base_height (x y z m : Int) (hm : m=1 ∨ m=7 ∨ m=13)
    (h : norm x y + 6*z*z = 3*m) : z=0 := by
  have hQ : 0 ≤ norm x y := by
    unfold norm
    have h1 := Int.sq_nonneg (2*x+y)
    have h2 := Int.sq_nonneg y
    grind
  have hz : -2 ≤ z ∧ z ≤ 2 := by
    apply Classical.byContradiction
    intro nh
    have hsq : 9 ≤ z*z := by
      by_cases hz : z < -2
      · have h' := Int.mul_nonneg (show 0 ≤ -z-3 by omega) (show 0 ≤ -z+3 by omega)
        grind
      · have h' := Int.mul_nonneg (show 0 ≤ z-3 by omega) (show 0 ≤ z+3 by omega)
        grind
    first | omega | grind
  have hn := not_six x y
  rcases hm with rfl | rfl | rfl <;>
    rcases (show z = -2 ∨ z = -1 ∨ z = 0 ∨ z = 1 ∨ z = 2 by omega) with rfl|rfl|rfl|rfl|rfl <;> omega

private theorem forced_height (e : Nat) (m x y z : Int) (hm : m=1 ∨ m=7 ∨ m=13)
    (h : norm x y + 6*z*z = 3*(4:Int)^e*m) : z=0 := by
  induction e generalizing x y z with
  | zero => exact base_height x y z m hm (by simpa using h)
  | succ e ih =>
    have he : norm x y + 6*z*z = 4*(3*4^e*m) := by rw [Int.pow_succ] at h; grind
    have hz := ih (x/2) (y/2) (z/2) (descend he)
    have h0 : (norm x y + 6*z*z)%4 = 0 := by omega
    have par : z%2=0 := by
      let i : Fin 4 := ⟨(x%4).toNat, by omega⟩
      let j : Fin 4 := ⟨(y%4).toNat, by omega⟩
      let k : Fin 4 := ⟨(z%4).toNat, by omega⟩
      have t := even_residues i j k
      have ci : (i.val : Int) = x%4 := by dsimp [i]; omega
      have cj : (j.val : Int) = y%4 := by dsimp [j]; omega
      have ck : (k.val : Int) = z%4 := by dsimp [k]; omega
      rw [ci,cj,ck] at t
      have hh := t (by unfold norm at *; simpa only [Int.add_emod, Int.mul_emod, Int.emod_emod] using h0)
      omega
    first | omega | grind

theorem missing_three_families (e m : Nat) (hm : m=1 ∨ m=7 ∨ m=13) :
    ¬ occurs (4^e*m) := by
  have hm' : (m:Int)=1 ∨ (m:Int)=7 ∨ (m:Int)=13 := by omega
  have hp : ((4:Int)^e * m)%3=1 := by
    induction e with
    | zero => simp; omega
    | succ e ih => rw [Int.pow_succ]; grind
  rintro ⟨h,u,v,hs | hd⟩
  · have a := hs.2
    simp only [Int.natCast_mul,Int.natCast_pow,Int.cast_ofNat_Int] at a
    have hz := forced_height e (m:Int) (3*u) (3*v) (h:Int) hm' (by unfold norm; grind)
    grind
  · have a := hd.2
    simp only [Int.natCast_mul,Int.natCast_pow,Int.cast_ofNat_Int] at a
    have hz := forced_height e (m:Int) (3*u+1) (3*v+1) (h:Int) hm' (by unfold norm; grind)
    first | omega | grind

private theorem not_two_mod_four (x y : Int) : norm x y % 4 ≠ 2 := by
  have small (i j : Fin 4) : norm (i.val : Int) j.val % 4 ≠ 2 := by
    revert i j
    decide
  let i : Fin 4 := ⟨(x%4).toNat, by omega⟩
  let j : Fin 4 := ⟨(y%4).toNat, by omega⟩
  have bad := small i j
  have ci : (i.val : Int) = x%4 := by dsimp [i]; omega
  have cj : (j.val : Int) = y%4 := by dsimp [j]; omega
  rw [ci,cj] at bad
  intro eq
  apply bad
  unfold norm at *
  simpa only [Int.add_emod, Int.mul_emod, Int.emod_emod] using eq

private theorem not_two_mod_three (x y : Int) : norm x y % 3 ≠ 2 := by
  have small (i j : Fin 3) : norm (i.val : Int) j.val % 3 ≠ 2 := by
    revert i j
    decide
  let i : Fin 3 := ⟨(x%3).toNat, by omega⟩
  let j : Fin 3 := ⟨(y%3).toNat, by omega⟩
  have bad := small i j
  have ci : (i.val : Int) = x%3 := by dsimp [i]; omega
  have cj : (j.val : Int) = y%3 := by dsimp [j]; omega
  rw [ci,cj] at bad
  intro eq
  apply bad
  unfold norm at *
  simpa only [Int.add_emod, Int.mul_emod, Int.emod_emod] using eq

private theorem square_mod_three (z : Int) : z*z%3=0 ∨ z*z%3=1 := by
  rw [Int.mul_emod]
  rcases (show z%3=0 ∨ z%3=1 ∨ z%3=2 by omega) with h|h|h <;> simp [h]

theorem missing_six (n : Nat) (hn : n=2 ∨ n=5 ∨ n=14 ∨ n=23 ∨ n=38 ∨ n=230) :
    ¬ occurs n := by
  rintro ⟨h,u,v,hs | hd⟩
  · have a : (n:Int) = 2*(h:Int)*(h:Int) + 3*norm u v := by
      have hh := hs.2
      unfold norm
      grind
    have pos : 0 ≤ norm u v := by
      have h1 := Int.sq_nonneg (2*u+v)
      have h2 := Int.sq_nonneg v
      unfold norm
      grind
    have bound : h ≤ 10 := by
      apply Classical.byContradiction
      intro nh
      have vv := Int.mul_nonneg (show 0 ≤ (h:Int)-11 by omega) (show 0 ≤ (h:Int)+11 by omega)
      have hn' : (n:Int) ≤ 230 := by omega
      grind
    have ex1 := hs.1
    have e3 := not_two_mod_three u v
    have e4 := not_two_mod_four u v
    have e9 := not_six u v
    rcases (show h=0 ∨ h=1 ∨ h=2 ∨ h=3 ∨ h=4 ∨ h=5 ∨ h=6 ∨ h=7 ∨ h=8 ∨ h=9 ∨ h=10 by omega) with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> omega
  · have a : (n:Int) = 2*((h:Int)*(h:Int))+3*(norm u v + u + v)+1 := by
      have hh := hd.2
      unfold norm
      grind
    have hs := square_mod_three (h:Int)
    omega

theorem conjectured_exclusions (n : Nat)
    (hex : n=2 ∨ n=5 ∨ n=14 ∨ n=23 ∨ n=38 ∨ n=230 ∨
      ∃ e m : Nat, n=4^e*m ∧ (m=1 ∨ m=7 ∨ m=13 ∨ ∃ k, m=16*k+10)) : ¬ occurs n := by
  rcases hex with h|h|h|h|h|h|⟨e,m,rfl,hm⟩
  all_goals first | exact missing_six _ (by omega) | skip
  rcases hm with h|h|h|⟨k,rfl⟩
  all_goals first | exact missing_three_families _ _ (by omega) | exact missing_squared_distance e k

#print axioms Barlow.conjectured_exclusions

#print axioms Barlow.missing_squared_distance

end Barlow
