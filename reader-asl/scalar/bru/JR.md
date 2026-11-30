---
id: PTO-SCALAR-JR
baseline_commit: a89a53d48f5708328be609fe2e6296ac8bdb4bc2
status: RECONCILED
---

## Decode

```asl
let n = UInt(SrcL);
let offset = SignExtend{PTO_XLEN}(simm12);
// SrcZero has no operand or readiness role.
```

## Operation

```asl
let base = Reg5[n];
let target = base + LSL(offset, 1);
if target[0] == '1' then
    InstructionPCFault(target);
    return;
end;
TPC = target;
```

## Internal reconciliation

<!-- NOT FOR MANUAL -->
- [Mnemonic owner](../../../asl/scalar/bru/JR.asl) — canonical fields, applicable forms and accepted contract.
- [top-level.asl](../../../asl/scalar/model/dispatch/top-level.asl) — `ExecuteScalarInstructionCore`
- [bru.asl](../../../asl/scalar/model/dispatch/bru.asl) — `ExecuteDecodedBRUForm`, JR case
- [semantics.asl](../../../asl/scalar/model/bru/semantics.asl) — `JumpRegister`
- [fault-precision.asl](../../../asl/arch/memory-model/fault-precision.asl) — `SetFaultWithCause`
- [JR boundary AVS](../../../tests/asl/scalar/bru/JR/scalar-bound-jr-fields-001.asl) — `ValidateScalarBRUBounds_JR`

The generated readiness checks use SrcL. The owner's zero-source role describes an encoding field with no readiness check or source read. Encoded SrcZero values 0 and 31 select the same operation with the same target. An odd computed target supplies the fault argument. Shared trap entry saves the pre-instruction TPC and selects the trap vector. The direct TPC assignment applies to the aligned target path.
