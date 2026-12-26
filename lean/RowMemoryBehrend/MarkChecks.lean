module

public import RowMemoryBehrend.CertCore
public import RowMemoryBehrend.WitnessW
public import RowMemoryBehrend.WitnessS
public import RowMemoryBehrend.WitnessS2
public import RowMemoryBehrend.WitnessS3
import RowMemoryBehrend.WitnessChecks

/-!
# Pure-Kernel Mark-Piece, S-Proxy Endpoint, Breakpoint & 21-Knot Certificates
(`RowMemoryBehrend.MarkChecks`)

Author: Alexander Stephen Donahue (ORCID: 0009-0006-8168-9648)
Affiliation: Independent Researcher, Spokane, Washington, USA
License: Apache-2.0

Every theorem in this module is verified by pure Lean 4 kernel reduction (`decide`),
with ZERO Mathlib imports and ZERO `native_decide`.
-/

@[expose] public section


set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxRecDepth 400000
set_option maxHeartbeats 8000000

namespace RowMemoryBehrend.Cert

theorem cert_mark_pieces :
    checkMarkPieces wTree = true := by decide

theorem cert_sproxy_endpoints :
    checkSProxyEndpointQ wTree ⟨-3019, 7500⟩ = true ∧
    checkSProxyEndpointQ wTree ⟨-32859671, 135870000⟩ = true := by decide

theorem cert_two_breakpoints :
    checkBreakpointQ wTree sTree ⟨-263329, 1048576⟩ = true ∧
    checkBreakpointQ wTree sTree ⟨263329, 2097152⟩ = true := by decide

theorem cert_mark_knots_0_6 :
    checkRange 0 7 (checkMarkKnot wTree sTree s2Tree s3Tree) = true := by decide

theorem cert_mark_knots_7_13 :
    checkRange 7 14 (checkMarkKnot wTree sTree s2Tree s3Tree) = true := by decide

theorem cert_mark_knots_14_20 :
    checkRange 14 21 (checkMarkKnot wTree sTree s2Tree s3Tree) = true := by decide

end RowMemoryBehrend.Cert
