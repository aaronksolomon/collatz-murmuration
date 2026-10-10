import CollatzCandidates.Endpoint

/-!
# LARCH1 candidate axiom-output request

UNEXECUTED. Run only in the prepared LARCH1 package via the LCR1/03 bounded
runner after the named modules have built at the exact delivered revisions.
Each command names an actual exported declaration, so a missing name is an
elaboration error rather than an empty successful audit result.

This file requests transitive axiom output for the principal source-coverage
declarations. It does not implement LCHECK1's acceptance policy or replace the
accepted-closure, all-declaration, freshness, replay or independent scope checks.
Save the complete output and its runner receipt; this source is not evidence
that any axiom check has run or passed.
-/

#print axioms CollatzCandidates.ProfileKernel.floor_mechanical_decomposition
#print axioms CollatzCandidates.ProfileKernel.floor_residue_lt
#print axioms CollatzCandidates.ProfileKernel.floorC_zero_or_one
#print axioms CollatzCandidates.ProfileKernel.prefixWord_recover
#print axioms CollatzCandidates.ProfileKernel.wordHeight_legal
#print axioms CollatzCandidates.ProfileKernel.wordHeight_prefix
#print axioms CollatzCandidates.ProfileKernel.wordHeight_ordinary
#print axioms CollatzCandidates.ProfileKernel.wordFromHeight_legal
#print axioms CollatzCandidates.ProfileKernel.wordHeight_wordFromHeight
#print axioms CollatzCandidates.ProfileKernel.wordFromHeight_wordHeight
#print axioms CollatzCandidates.ProfileKernel.wordHeight_exactGapGcd_iff
#print axioms CollatzCandidates.QuotientArithmetic.wordsNumerator_eq_range
#print axioms CollatzCandidates.QuotientArithmetic.profileCellSubtractionsExact
#print axioms CollatzCandidates.QuotientArithmetic.cellWeightPositive
#print axioms CollatzCandidates.QuotientArithmetic.wordMassBalance
#print axioms CollatzCandidates.QuotientArithmetic.profileMassBalance
#print axioms CollatzCandidates.QuotientArithmetic.wordGcdContent
#print axioms CollatzCandidates.QuotientArithmetic.profileGcdContent
#print axioms CollatzCandidates.QuotientArithmetic.baselineGcdContent
#print axioms CollatzCandidates.QuotientArithmetic.reducedFactorsCoprime
#print axioms CollatzCandidates.EndpointArithmetic.wordEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.profileEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.positiveWordEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.positiveProfileEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.positiveDeterminantProfileEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.wordEndpointOfCyclicComposition
#print axioms CollatzCandidates.EndpointArithmetic.reducedEndpoint_strictMassBound
#print axioms CollatzCandidates.EndpointArithmetic.reducedEndpoint_sourceSubtraction
#print axioms CollatzCandidates.ProfileKernel.word_coefficient_total_eq_quotientCount
#print axioms CollatzCandidates.ProfileKernel.word_source_parameters
#print axioms CollatzCandidates.EndpointArithmetic.wordDerivedEndpointOfComposition
