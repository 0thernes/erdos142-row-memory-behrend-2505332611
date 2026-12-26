module

public import RowMemoryBehrend.CertCore
public import RowMemoryBehrend.WitnessW
public import RowMemoryBehrend.WitnessS
import RowMemoryBehrend.MarkChecks

/-! # Pure-Kernel Ordinary-Node Certificate Shard 00: `[0, 1415)` -/

@[expose] public section


set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxRecDepth 200000
set_option maxHeartbeats 4000000

namespace RowMemoryBehrend.Cert

theorem cert_ord_00 :
    checkRange 0 1415 (checkOrdNode wTree sTree) = true := by decide

end RowMemoryBehrend.Cert
