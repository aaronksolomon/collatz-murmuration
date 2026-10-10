import CollatzCandidates.Incoming

/-!
Explicit transitive-axiom print scope for the Incoming candidate. Run only in
the pinned package via the readiness receipt's bounded runner. Printed output
requires review against the round trust policy; the file itself proves no
acceptance and replaces none of LCHECK1/LCR1's closure or replay checks.
-/

#print axioms CollatzCandidates.Incoming.Path.start_positive
#print axioms CollatzCandidates.Incoming.Path.end_positive
#print axioms CollatzCandidates.Incoming.Path.positive_letters
#print axioms CollatzCandidates.Incoming.Path.balance
#print axioms CollatzCandidates.Incoming.Path.congruent
#print axioms CollatzCandidates.Incoming.Path.start_unique
#print axioms CollatzCandidates.Incoming.Path.numerator_lt
#print axioms CollatzCandidates.Incoming.predecessor_of_congruent
#print axioms CollatzCandidates.Incoming.strip_last
#print axioms CollatzCandidates.Incoming.exists_path_of_congruent
#print axioms CollatzCandidates.Incoming.congruent_iff_exists_path
#print axioms CollatzCandidates.Incoming.exact_exponent
#print axioms CollatzCandidates.Incoming.successor_not_divisible_by_three
#print axioms CollatzCandidates.Incoming.endpoints_modEq
